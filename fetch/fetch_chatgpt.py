#!/usr/bin/env python3
"""Fetch the ChatGPT sandbox Python sets (fetch/requests-chatgpt/<set>.txt, exact name==version pins, Python 3.13)
into wheelhouse/wheels/<set>/.

Owner rule (2026-12-12 02:18 IST): a wheel of 100,000,000 bytes or more is KEPT and the workflow splits it into
95,000,000-byte parts (fetch/size_guard.py --fix): <wheel>.part01, .part02 ... + <wheel>.parts.sha256.
Rebuild before installing: cat <wheel>.part?? > <wheel> && sha256sum -c <wheel>.parts.sha256. Per package: a ready binary/pure wheel for CPython 3.13
manylinux x86_64 first; if PyPI has none, `pip wheel --no-deps` builds it here and keeps it only if it is pure
(py3-none-any). `+cpu` pins use the PyTorch CPU index. Writes MANIFEST.txt and FETCH-REPORT.md per set.
"""
import concurrent.futures as cf, hashlib, pathlib, re, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
LIMIT = 100_000_000
PLAT = ["manylinux_2_17_x86_64", "manylinux2014_x86_64", "manylinux_2_28_x86_64", "manylinux_2_34_x86_64",
        "manylinux_2_5_x86_64", "manylinux1_x86_64", "manylinux_2_12_x86_64", "manylinux_2_24_x86_64",
        "manylinux_2_27_x86_64", "manylinux_2_31_x86_64", "manylinux_2_35_x86_64", "manylinux_2_39_x86_64",
        "manylinux_2_18_x86_64", "manylinux_2_26_x86_64", "manylinux_2_29_x86_64", "manylinux_2_30_x86_64",
        "manylinux_2_32_x86_64", "manylinux_2_36_x86_64", "manylinux_2_38_x86_64"]
TORCH = "https://download.pytorch.org/whl/cpu"


def pip(args):
    return subprocess.run([sys.executable, "-m", "pip"] + args, capture_output=True, text=True)


def last(r):
    return ((r.stderr or r.stdout).strip().splitlines() or ["?"])[-1][:200]


def one(pkg, out):
    extra = ["--extra-index-url", TORCH] if "+cpu" in pkg else []
    with tempfile.TemporaryDirectory() as tmp:
        plat = sum((["--platform", p] for p in PLAT), [])
        r = pip(["download", "-q", "--no-deps", "--only-binary=:all:", "--python-version", "3.13",
                 "--implementation", "cp", "--abi", "cp313", "--abi", "abi3", "--abi", "none", "-d", tmp]
                + plat + extra + [pkg])
        how = "wheel"
        if r.returncode:
            r2 = pip(["wheel", "-q", "--no-deps", "-w", tmp] + extra + [pkg])
            if r2.returncode:
                return pkg, "FAILED", last(r) + " | build: " + last(r2)
            how = "built"
        files = list(pathlib.Path(tmp).glob("*.whl"))
        if not files:
            return pkg, "FAILED", "no wheel produced"
        w = files[0]
        if how == "built" and not w.name.endswith("-none-any.whl"):
            return pkg, "FAILED", "no portable wheel on PyPI and the local build is platform-specific (%s)" % w.name
        size = w.stat().st_size
        w.rename(out / w.name)
        if size >= LIMIT:
            return pkg, "OK (split)", "%s is %d bytes: stored as 95 MB parts, join before installing" % (w.name, size)
        return pkg, "OK" if how == "wheel" else "OK (built, pure)", w.name


report = []
for req in sorted((ROOT / "fetch/requests-chatgpt").glob("*.txt")):
    name = req.stem
    out = ROOT / "wheelhouse/wheels" / name
    out.mkdir(parents=True, exist_ok=True)
    for pat in ("*.whl", "*.whl.part*", "*.whl.parts.sha256"):
        for old in out.glob(pat):
            old.unlink()
    pkgs = [re.split(r"\s+#", l, maxsplit=1)[0].strip() for l in req.read_text().splitlines()]
    pkgs = [p for p in pkgs if p and not p.startswith("#")]
    with cf.ThreadPoolExecutor(8) as ex:
        res = sorted(ex.map(lambda p: one(p, out), pkgs), key=lambda t: t[0].lower())
    wheels = sorted(out.glob("*.whl"))
    (out / "MANIFEST.txt").write_text("# sha256  bytes  file\n" + "".join(
        f"{hashlib.sha256(w.read_bytes()).hexdigest()}  {w.stat().st_size:>10}  {w.name}\n" for w in wheels))
    count = lambda s: sum(1 for r in res if r[1].startswith(s))
    md = [f"# {name} - fetch report", "",
          f"Source: ChatGPT sandbox inventory 2026-12-11 (Python 3.13.5). Requested {len(pkgs)}: "
          f"OK {count('OK')} (of them split into 95 MB parts: {count('OK (split)')}), failed {count('FAILED')}.", "",
          "Install offline: `pip install --no-index --find-links wheelhouse/wheels/%s <package>`" % name, "",
          "Split wheels (>= 100 MB): first `cat <wheel>.part?? > <wheel> && sha256sum -c <wheel>.parts.sha256`.", "",
          "| Package | Result | Detail |", "|---|---|---|"]
    md += [f"| `{p}` | {s} | {d.replace('|', '/')} |" for p, s, d in res]
    (out / "FETCH-REPORT.md").write_text("\n".join(md) + "\n")
    report.append(f"{name}: {len(wheels)} wheels kept of {len(pkgs)} requested; "
                  f"split {count('OK (split)')}, failed {count('FAILED')}")
print("\n".join(report))
pathlib.Path("fetch-report.txt").write_text("\n".join(report) + "\n")
