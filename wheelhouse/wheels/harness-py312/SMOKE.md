# Smoke test (Linux-7.0.0-1018-aws-x86_64-with-glibc2.39, Python 3.12.16)

Offline install of every wheel here (`--no-index --no-deps`): OK.

Imports: 55/57 OK. A failure here usually means a missing SYSTEM library (ImageMagick for wand, PortAudio for sounddevice, LibreOffice UNO for pyoo/unoserver, Java for tabula) - those are Ubuntu packages in public-toolbox-4.

`pip check`: camelot-py 1.0.9 has requirement pypdf<6.0,>=4.0; python_version >= "3.12", but you have pypdf 6.17.0.

| module | import | version |
|---|---|---|
| numpy | OK | 2.5.4 |
| pandas | OK | 3.0.6 |
| scipy | OK | 1.18.1 |
| sympy | OK | 1.14.0 |
| sklearn | OK | 1.9.1 |
| skimage | OK | 0.26.0 |
| networkx | OK | 3.7 |
| matplotlib | OK | 3.11.2 |
| seaborn | OK | 0.13.2 |
| docx | OK | 1.2.0 |
| pptx | OK | 1.0.2 |
| openpyxl | OK | 3.1.5 |
| xlsxwriter | OK | 3.2.9 |
| odf | OK |  |
| pypdf | OK | 6.17.0 |
| pdfplumber | OK | 0.11.10 |
| pikepdf | OK | 10.16.0 |
| pypdfium2 | OK |  |
| reportlab | OK | 5.0.1 |
| camelot | OK | 1.0.9 |
| tabula | OK | 2.10.0 |
| img2pdf | OK | 0.6.3 |
| markitdown | OK | 0.1.7 |
| magika | OK | 0.6.3 |
| cv2 | OK | 5.0.0 |
| PIL | OK | 13.0.0 |
| mediapipe | OK | 0.10.33 |
| onnxruntime | OK | 1.31.0 |
| pytesseract | OK | 0.3.13 |
| imageio | OK | 2.38.1 |
| imageio_ffmpeg | OK | 0.6.0 |
| wand | OK | 0.7.2 |
| flask | OK | 3.1.3 |
| requests | OK | 2.34.2 |
| bs4 | OK | 4.15.0 |
| lxml | OK | 6.1.3 |
| jinja2 | OK | 3.1.6 |
| playwright | OK |  |
| mkdocs | OK | 1.6.1 |
| material | OK | 9.7.7 |
| markdown | OK | 3.11.2 |
| marko | OK | 2.1.2 |
| mistune | OK | 3.3.4 |
| markdownify | OK |  |
| pdf2image | OK |  |
| pdfkit | OK | 1.0.0 |
| pyoo | FAIL | ModuleNotFoundError: No module named 'uno' |
| unoserver | OK |  |
| graphviz | OK | 0.21 |
| psutil | OK | 7.2.2 |
| watchdog | OK |  |
| sounddevice | FAIL | OSError: PortAudio library not found |
| tifffile | OK | 2026.9.20 |
| yaml | OK | 6.0.3 |
| dotenv | OK |  |
| grip | OK | 4.6.2 |
| cryptography | OK | 50.0.2 |
