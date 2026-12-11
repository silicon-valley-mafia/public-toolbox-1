# public-toolbox-1 — Python

Offline Python packages (wheels, sdists, requirement sets) for agents and sandboxes without a live package index.
Moved from the private shard `artifacts-5` on 2026-12-11.

| folder | what |
|---|---|
| `wheelhouse/` | VLSI / data / document wheelhouse: `wheels/core`, `wheels/document`, `wheels/vlsi`, `wheels/optional` (Linux cp312), `wheels/telegram-linux-py311`, `wheels/telegram-windows-py311`; `requirements/*.txt`; README / MANIFEST |
| `wheelhouse/wheels/render-ppt-win-py313/` | PPT / render stack wheels (Windows cp313 + pure Python): python-pptx, CairoSVG, PyMuPDF 2.1, reportlab, onnxruntime, ... |
| `wheelhouse/requirements/render/` | requirement sets for the render stack (CairoSVG, extras) |
| `wheelhouse/wheels/render-cairosvg-linux-py312/` | CairoSVG 2.8.2 + deps for Linux cp312 (pillow 13.0.0, cffi, cairocffi, ...) |
| `wheelhouse/bundles/cairosvg/` | the same set as one `tar.xz` split in parts + `MANIFEST.json` / `MANIFEST.sha256` |
| `wheelhouse/wheels/eda-py312/` | Linux x86_64 CPython 3.12 VLSI set (Coach request 2026-12-11): **yowasp-yosys** (Yosys synthesis as WebAssembly, no compiler needed) + wasmtime, **wavedrom** + svgwrite (timing diagrams), **pyslang** (SystemVerilog parse/lint), pyverilog 1.3.0 wheel, xmlschema, quine-mccluskey. Smoke-tested offline (yosys synthesises a mux). `MANIFEST.txt` has SHA-256s |
| `wheelhouse/wheels/doc-extras-py312/` | Linux x86_64 CPython 3.12 doc / chart extras (Coach request 2026-12-11, RFAST R-20..R-31): squarify, qrcode, colorcet, palettable, mplcyberpunk, matplotlib-venn, adjustText, opensimplex, **render-pptx** (slides to PNG via python-pptx + Pillow) + deps (matplotlib 3.10.9 pinned <3.11 for mplcyberpunk, numpy, scipy, pillow, python-pptx, ...). Offline install + import tested. `MANIFEST.txt` = name, version, bytes, sha256. Whole files, no store/parts |
| `tools/` | helper scripts: `mount_wheels.py` (use wheels without pip), `package_wheel_bundle.py`, `pptx_preflight.py`, `validate_sources.py` |
| `store/parts/` | older large wheels split into <=950,000-byte parts (legacy 1 MB fetch limit); `store/MANIFEST.csv` has SHA-256s; join parts in order. New files are NOT split: read them whole with the MCP `read_file_padded` (16 MiB per call, files up to 100 MB) |

Install offline: `pip install --no-index --find-links wheelhouse/wheels/core <pkg>`.
Sibling repos: `public-toolbox-2` (npm / Node), `public-toolbox-3` (other tools, fonts, icons, schemas), `public-toolbox-4` (Linux x86_64 Debian/Ubuntu package sets).
Upstream licences apply to each package.

## Adding wheels

Put requirement lines in `fetch/requests/<set>.txt` and push: the `fetch-wheels` workflow downloads
(or builds, pure-Python only) the wheels into `wheelhouse/wheels/<set>/`, installs them offline in a
fresh venv (a `# import: mod ...` line in the request = import test), runs `fetch/smoke_eda.sh` and commits.
A set whose request file did not change is not refetched; version pins in a request constrain the whole set.
Catalogue of all toolboxes: [public-toolbox-index](https://github.com/silicon-valley-mafia/public-toolbox-index).
