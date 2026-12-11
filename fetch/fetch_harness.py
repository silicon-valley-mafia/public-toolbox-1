#!/usr/bin/env python3
"""Download an exact pinned package set (fetch/requests-exact/<set>.txt) into wheelhouse/wheels/<set>/.

One joint `pip wheel --no-deps` first (the list is the complete set); if that fails, every line is
retried alone and failures are reported. Plain linux_x86_64 builds (compiled here, not portable)
are removed and reported. Writes MANIFEST.txt (sha256, bytes, file) and fetch-report.txt.
"""
import hashlib, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
report = []
for req in sorted((ROOT / "fetch/requests-exact").glob("*.txt")):
    name = req.stem
    out = ROOT / "wheelhouse/wheels" / name
    out.mkdir(parents=True, exist_ok=True)
    pkgs = [re.split(r"\s+#", l, maxsplit=1)[0].strip() for l in req.read_text().splitlines()]
    pkgs = [p for p in pkgs if p and not p.startswith("#")]
    base = [sys.executable, "-m", "pip", "wheel", "-q", "--no-deps", "--wheel-dir", str(out)]
    if subprocess.run(base + pkgs, capture_output=True, text=True).returncode:
        for p in pkgs:
            r = subprocess.run(base + [p], capture_output=True, text=True)
            if r.returncode:
                report.append(f"{name}: {p}: FAILED: {(r.stderr.strip().splitlines() or ['?'])[-1]}")
    for w in out.glob("*-linux_x86_64.whl"):
        w.unlink()
        report.append(f"{name}: removed non-portable build {w.name}")
    wheels = sorted(out.glob("*.whl"))
    (out / "MANIFEST.txt").write_text("# sha256  bytes  file\n" + "".join(
        f"{hashlib.sha256(w.read_bytes()).hexdigest()}  {w.stat().st_size:>10}  {w.name}\n" for w in wheels))
    (ROOT / "wheelhouse/requirements").mkdir(parents=True, exist_ok=True)
    (ROOT / "wheelhouse/requirements" / req.name).write_text(req.read_text())
    report.append(f"{name}: {len(wheels)} wheels for {len(pkgs)} requested packages")
print("\n".join(report))
pathlib.Path("fetch-report.txt").write_text("\n".join(report) + "\n")
