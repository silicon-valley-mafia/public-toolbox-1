#!/usr/bin/env bash
# Install every wheel of the harness set OFFLINE (--no-index --no-deps) into a fresh venv,
# run pip check and import each main module. Writes wheelhouse/wheels/harness-py312/SMOKE.md.
set -uo pipefail
W="$PWD/wheelhouse/wheels/harness-py312"
python -m venv /tmp/v && . /tmp/v/bin/activate
python -m pip install -q --no-index --no-deps "$W"/*.whl || { echo "OFFLINE INSTALL FAILED"; exit 1; }
python - "$W/SMOKE.md" <<'PY'
import importlib, platform, subprocess, sys
mods = """numpy pandas scipy sympy sklearn skimage networkx matplotlib seaborn docx pptx openpyxl xlsxwriter
odf pypdf pdfplumber pikepdf pypdfium2 reportlab camelot tabula img2pdf markitdown magika cv2 PIL mediapipe
onnxruntime pytesseract imageio imageio_ffmpeg wand flask requests bs4 lxml jinja2 playwright mkdocs material
markdown marko mistune markdownify pdf2image pdfkit pyoo unoserver graphviz psutil watchdog sounddevice
tifffile yaml dotenv grip cryptography""".split()
rows, bad = [], 0
for m in mods:
    try:
        mod = importlib.import_module(m)
        rows.append(f"| {m} | OK | {getattr(mod, '__version__', '')} |")
    except BaseException as e:
        bad += 1
        rows.append(f"| {m} | FAIL | {type(e).__name__}: {str(e)[:120].replace('|', '/')} |")
chk = subprocess.run([sys.executable, "-m", "pip", "check"], capture_output=True, text=True).stdout.strip()
open(sys.argv[1], "w").write(
    f"# Smoke test ({platform.platform()}, Python {platform.python_version()})\n\n"
    f"Offline install of every wheel here (`--no-index --no-deps`): OK.\n\n"
    f"Imports: {len(mods) - bad}/{len(mods)} OK. A failure here usually means a missing SYSTEM library "
    f"(ImageMagick for wand, PortAudio for sounddevice, LibreOffice UNO for pyoo/unoserver, Java for tabula) - "
    f"those are Ubuntu packages in public-toolbox-4.\n\n`pip check`: {chk or 'No broken requirements found.'}\n\n"
    "| module | import | version |\n|---|---|---|\n" + "\n".join(rows) + "\n")
print(open(sys.argv[1]).read())
PY
