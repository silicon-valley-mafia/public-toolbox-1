#!/usr/bin/env python3
"""Fetch one wheel set per fetch/requests/<set>.txt into wheelhouse/wheels/<set>/.

Runs on GitHub Actions (ubuntu, CPython 3.12). Ready wheels are downloaded;
sdist-only packages are built with `pip wheel`. A built wheel tagged plain
linux_x86_64 (C code compiled on the runner) is NOT portable, so it is removed
and reported. Writes wheelhouse/wheels/<set>/MANIFEST.txt and copies the
request list to wheelhouse/requirements/<set>.txt.
"""
import hashlib, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
report = []
for req in sorted((ROOT / "fetch/requests").glob("*.txt")):
    name = req.stem
    out = ROOT / "wheelhouse/wheels" / name
    out.mkdir(parents=True, exist_ok=True)
    pkgs = [re.split(r"\s+#", l, maxsplit=1)[0].strip() for l in req.read_text().splitlines()]
    pkgs = [p for p in pkgs if p and not p.startswith("#")]
    for p in pkgs:  # one by one so a single failure does not stop the set
        r = subprocess.run([sys.executable, "-m", "pip", "wheel", "-q", "--wheel-dir", str(out), p],
                           capture_output=True, text=True)
        status = "ok" if r.returncode == 0 else "FAILED: " + (r.stderr.strip().splitlines() or ["?"])[-1]
        report.append(f"{name}: {p}: {status}")
    for w in out.glob("*.whl"):
        if w.name.endswith("-linux_x86_64.whl"):
            w.unlink()
            report.append(f"{name}: removed non-portable build {w.name}")
    lines = [f"{hashlib.sha256(w.read_bytes()).hexdigest()}  {w.stat().st_size:>10}  {w.name}"
             for w in sorted(out.glob("*.whl"))]
    (out / "MANIFEST.txt").write_text("# sha256  bytes  file\n" + "\n".join(lines) + "\n")
    (ROOT / "wheelhouse/requirements").mkdir(parents=True, exist_ok=True)
    (ROOT / "wheelhouse/requirements" / req.name).write_text(req.read_text())
print("\n".join(report))
pathlib.Path("fetch-report.txt").write_text("\n".join(report) + "\n")
