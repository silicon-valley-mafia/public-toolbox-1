#!/usr/bin/env python3
"""Fetch one wheel set per fetch/requests/<set>.txt into wheelhouse/wheels/<set>/.

Runs on GitHub Actions (ubuntu, CPython 3.12). Ready wheels are downloaded;
sdist-only packages are built with `pip wheel`. A built wheel tagged plain
linux_x86_64 (C code compiled on the runner) is NOT portable, so it is removed
and reported. Writes wheelhouse/wheels/<set>/MANIFEST.txt (name, version,
bytes, sha256, file) and copies the request list to
wheelhouse/requirements/<set>.txt.

A set whose request list is unchanged since its last fetch (same text as
wheelhouse/requirements/<set>.txt) is skipped, so adding a new set never
re-downloads (and silently upgrades) the existing ones. FORCE=1 refetches all.

A line "# import: mod1 mod2 ..." in the request list makes the set get an
offline install into a fresh venv + an import of each module; a failure there
fails the run, so a broken set is never committed.
"""
import hashlib, os, pathlib, re, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
report = []
failed = False
for req in sorted((ROOT / "fetch/requests").glob("*.txt")):
    name = req.stem
    out = ROOT / "wheelhouse/wheels" / name
    done = ROOT / "wheelhouse/requirements" / req.name
    if os.environ.get("FORCE") != "1" and done.exists() and done.read_text() == req.read_text() and (out / "MANIFEST.txt").exists():
        report.append(f"{name}: request unchanged, skipped")
        continue
    out.mkdir(parents=True, exist_ok=True)
    text = req.read_text()
    pkgs = [re.split(r"\s+#", l, maxsplit=1)[0].strip() for l in text.splitlines()]
    pkgs = [p for p in pkgs if p and not p.startswith("#")]
    # version-pinned lines (e.g. matplotlib<3.11) also constrain every other package's dependencies
    cons = pathlib.Path(tempfile.mkstemp(suffix=".txt")[1])
    cons.write_text("\n".join(p for p in pkgs if re.search(r"[<>=!~]", p)) + "\n")
    for p in pkgs:  # one by one so a single failure does not stop the set
        r = subprocess.run([sys.executable, "-m", "pip", "wheel", "-q", "-c", str(cons), "--wheel-dir", str(out), p],
                           capture_output=True, text=True)
        status = "ok" if r.returncode == 0 else "FAILED: " + (r.stderr.strip().splitlines() or ["?"])[-1]
        report.append(f"{name}: {p}: {status}")
    for w in out.glob("*.whl"):
        if w.name.endswith("-linux_x86_64.whl"):
            w.unlink()
            report.append(f"{name}: removed non-portable build {w.name}")
    lines = []
    for w in sorted(out.glob("*.whl")):
        dist, ver = w.name.split("-")[:2]
        lines.append(f"{dist:<28} {ver:<14} {w.stat().st_size:>10}  {hashlib.sha256(w.read_bytes()).hexdigest()}  {w.name}")
    (out / "MANIFEST.txt").write_text("# name  version  bytes  sha256  file\n" + "\n".join(lines) + "\n")
    m = re.search(r"^#\s*import:\s*(.+)$", text, re.M)
    if m:
        with tempfile.TemporaryDirectory() as d:
            py = pathlib.Path(d) / "bin/python"
            subprocess.run([sys.executable, "-m", "venv", d], check=True)
            r = subprocess.run([str(py), "-m", "pip", "install", "-q", "--no-index", "--find-links", str(out), *pkgs],
                               capture_output=True, text=True)
            if r.returncode == 0:
                mods = m.group(1).split()
                code = "import importlib,sys\nfor m in sys.argv[1:]: importlib.import_module(m)\nprint('ok')"
                r = subprocess.run([str(py), "-c", code, *mods], capture_output=True, text=True,
                                   env={**os.environ, "MPLBACKEND": "Agg"})
            ok = r.returncode == 0
            failed |= not ok
            report.append(f"{name}: offline install + import {m.group(1).strip()}: " +
                          ("ok" if ok else "FAILED: " + (r.stderr.strip().splitlines() or ["?"])[-1]))
    (ROOT / "wheelhouse/requirements").mkdir(parents=True, exist_ok=True)
    done.write_text(text)
print("\n".join(report))
pathlib.Path("fetch-report.txt").write_text("\n".join(report) + "\n")
sys.exit(1 if failed else 0)
