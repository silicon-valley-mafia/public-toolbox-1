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
| `tools/` | helper scripts: `mount_wheels.py` (use wheels without pip), `package_wheel_bundle.py`, `pptx_preflight.py`, `validate_sources.py` |
| `store/parts/` | the larger wheels split into <=950,000-byte parts for 1 MB fetch limits; `store/MANIFEST.csv` (shared, lists all three toolboxes) has SHA-256s; join parts in order |

Install offline: `pip install --no-index --find-links wheelhouse/wheels/core <pkg>`.
Sibling repos: `public-toolbox-2` (npm / Node), `public-toolbox-3` (other tools, fonts, apps).
Upstream licences apply to each package.

## Adding wheels

Put requirement lines in `fetch/requests/<set>.txt` and push: the `fetch-wheels` workflow downloads
(or builds, pure-Python only) the wheels into `wheelhouse/wheels/<set>/`, installs them offline in a
fresh venv, runs `fetch/smoke_eda.sh`, splits files over 950,000 bytes into `store/parts/` and commits.
Catalogue of all toolboxes: [public-toolbox-index](https://github.com/silicon-valley-mafia/public-toolbox-index).
