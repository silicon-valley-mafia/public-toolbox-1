# VLSI Python Wheelhouse

Offline Python package bundle for the internship VLSI coach agent.

Target:
- Microsoft Azure Linux 3.0
- x86_64
- CPython 3.12
- glibc 2.38
- manylinux_2_17_x86_64
- manylinux2014_x86_64 fallback

Offline installation:

python3.12 -m pip install --no-index --find-links=./wheels/core -r requirements/core.txt
python3.12 -m pip install --no-index --find-links=./wheels/vlsi -r requirements/vlsi.txt
python3.12 -m pip install --no-index --find-links=./wheels/document -r requirements/document.txt
python3.12 -m pip install --no-index --find-links=./wheels/optional -r requirements/optional.txt

Python packages only. This does not contain Cadence, Synopsys, Yosys, OpenSTA,
OpenTimer, Verilator, Icarus Verilog, GTKWave, or other standalone EDA binaries.
