# chatgpt-py313-tool - fetch report

Source: ChatGPT sandbox inventory 2026-12-11 (Python 3.13.5). Requested 55: OK 54 (of them split into 95 MB parts: 0), failed 1.

Install offline: `pip install --no-index --find-links wheelhouse/wheels/chatgpt-py313-tool <package>`

Split wheels (>= 100 MB): first `cat <wheel>.part?? > <wheel> && sha256sum -c <wheel>.parts.sha256`.

| Package | Result | Detail |
|---|---|---|
| `ace-tools==0.0.1` | FAILED | ERROR: No matching distribution found for ace-tools==0.0.1 / build: ERROR: No matching distribution found for ace-tools==0.0.1 |
| `annotated-types==0.7.0` | OK | annotated_types-0.7.0-py3-none-any.whl |
| `anyio==4.12.1` | OK | anyio-4.12.1-py3-none-any.whl |
| `bleach==6.3.0` | OK | bleach-6.3.0-py3-none-any.whl |
| `certifi==2026.2.25` | OK | certifi-2026.2.25-py3-none-any.whl |
| `click==8.3.1` | OK | click-8.3.1-py3-none-any.whl |
| `click==8.3.2` | OK | click-8.3.2-py3-none-any.whl |
| `decorator==5.2.1` | OK | decorator-5.2.1-py3-none-any.whl |
| `fastapi==0.111.0` | OK | fastapi-0.111.0-py3-none-any.whl |
| `httptools==0.7.1` | OK | httptools-0.7.1-cp313-cp313-manylinux1_x86_64.manylinux_2_28_x86_64.manylinux_2_5_x86_64.whl |
| `idna==3.11` | OK | idna-3.11-py3-none-any.whl |
| `ipykernel==7.1.0` | OK | ipykernel-7.1.0-py3-none-any.whl |
| `ipython==9.12.0` | OK | ipython-9.12.0-py3-none-any.whl |
| `jedi==0.19.2` | OK | jedi-0.19.2-py2.py3-none-any.whl |
| `jupyter-events==0.12.0` | OK | jupyter_events-0.12.0-py3-none-any.whl |
| `jupyter_client==8.6.1` | OK | jupyter_client-8.6.1-py3-none-any.whl |
| `jupyter_core==5.5.1` | OK | jupyter_core-5.5.1-py3-none-any.whl |
| `jupyter_server==2.14.0` | OK | jupyter_server-2.14.0-py3-none-any.whl |
| `jupyterlab==4.1.8` | OK | jupyterlab-4.1.8-py3-none-any.whl |
| `jupyterlab_server==2.27.1` | OK | jupyterlab_server-2.27.1-py3-none-any.whl |
| `markdown-it-py==4.0.0` | OK | markdown_it_py-4.0.0-py3-none-any.whl |
| `matplotlib-inline==0.2.1` | OK | matplotlib_inline-0.2.1-py3-none-any.whl |
| `mistune==3.2.0` | OK | mistune-3.2.0-py3-none-any.whl |
| `numpy==2.4.4` | OK | numpy-2.4.4-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl |
| `orjson==3.11.8` | OK | orjson-3.11.8-cp313-cp313-manylinux_2_17_x86_64.manylinux2014_x86_64.whl |
| `overrides==7.7.0` | OK | overrides-7.7.0-py3-none-any.whl |
| `packaging==26.1` | OK | packaging-26.1-py3-none-any.whl |
| `pandas==3.0.2` | OK | pandas-3.0.2-cp313-cp313-manylinux_2_24_x86_64.manylinux_2_28_x86_64.whl |
| `parso==0.8.6` | OK | parso-0.8.6-py2.py3-none-any.whl |
| `platformdirs==4.9.6` | OK | platformdirs-4.9.6-py3-none-any.whl |
| `pydantic-settings==2.13.1` | OK | pydantic_settings-2.13.1-py3-none-any.whl |
| `pydantic==2.12.5` | OK | pydantic-2.12.5-py3-none-any.whl |
| `pydantic==2.13.2` | OK | pydantic-2.13.2-py3-none-any.whl |
| `pydantic_core==2.41.5` | OK | pydantic_core-2.41.5-cp313-cp313-manylinux_2_17_x86_64.manylinux2014_x86_64.whl |
| `pydantic_core==2.46.2` | OK | pydantic_core-2.46.2-cp313-cp313-manylinux_2_17_x86_64.manylinux2014_x86_64.whl |
| `python-json-logger==4.1.0` | OK | python_json_logger-4.1.0-py3-none-any.whl |
| `python-multipart==0.0.26` | OK | python_multipart-0.0.26-py3-none-any.whl |
| `requests==2.33.1` | OK | requests-2.33.1-py3-none-any.whl |
| `rich-toolkit==0.19.7` | OK | rich_toolkit-0.19.7-py3-none-any.whl |
| `rpds-py==0.30.0` | OK | rpds_py-0.30.0-cp313-cp313-manylinux_2_17_x86_64.manylinux2014_x86_64.whl |
| `soupsieve==2.8.3` | OK | soupsieve-2.8.3-py3-none-any.whl |
| `starlette==0.37.2` | OK | starlette-0.37.2-py3-none-any.whl |
| `tinycss2==1.4.0` | OK | tinycss2-1.4.0-py3-none-any.whl |
| `tornado==6.5.5` | OK | tornado-6.5.5-cp39-abi3-manylinux1_x86_64.manylinux_2_28_x86_64.manylinux_2_5_x86_64.whl |
| `traitlets==5.14.3` | OK | traitlets-5.14.3-py3-none-any.whl |
| `typer==0.24.1` | OK | typer-0.24.1-py3-none-any.whl |
| `typing-inspection==0.4.2` | OK | typing_inspection-0.4.2-py3-none-any.whl |
| `typing_extensions==4.15.0` | OK | typing_extensions-4.15.0-py3-none-any.whl |
| `tzdata==2026.1` | OK | tzdata-2026.1-py2.py3-none-any.whl |
| `ujson==5.12.0` | OK | ujson-5.12.0-cp313-cp313-manylinux_2_24_x86_64.manylinux_2_28_x86_64.whl |
| `urllib3==2.6.3` | OK | urllib3-2.6.3-py3-none-any.whl |
| `uvicorn==0.40.0` | OK | uvicorn-0.40.0-py3-none-any.whl |
| `uvicorn==0.44.0` | OK | uvicorn-0.44.0-py3-none-any.whl |
| `watchfiles==1.1.1` | OK | watchfiles-1.1.1-cp313-cp313-manylinux_2_17_x86_64.manylinux2014_x86_64.whl |
| `wcwidth==0.6.0` | OK | wcwidth-0.6.0-py3-none-any.whl |
