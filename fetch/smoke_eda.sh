#!/usr/bin/env bash
# Install the eda-py312 set OFFLINE into a fresh venv and use each tool once.
set -euo pipefail
W="$PWD/wheelhouse/wheels/eda-py312"
python -m venv /tmp/v && . /tmp/v/bin/activate
python -m pip install -q --no-index --find-links "$W" yowasp-yosys wavedrom svgwrite pyslang pyverilog xmlschema quine-mccluskey
if ls "$W" | grep -qi '^pyeda'; then python -m pip install -q --no-index --find-links "$W" pyeda; else echo "pyeda: no portable wheel"; fi
cd /tmp
echo 'module mux2(input a, b, s, output y); assign y = s ? b : a; endmodule' > mux.v
yowasp-yosys -q -p "read_verilog mux.v; synth -top mux2; tee -o yosys.txt stat"
grep -qi "cells" yosys.txt && cat yosys.txt
python - <<'PY'
import pyslang, wavedrom, xmlschema, pyverilog
ST = getattr(pyslang, "SyntaxTree", None) or pyslang.syntax.SyntaxTree
t = ST.fromText("module m(input logic a, output logic y); assign y = ~a; endmodule")
assert len(t.diagnostics) == 0, "pyslang diagnostics"
wavedrom.render('{"signal":[{"name":"clk","wave":"p...."},{"name":"d","wave":"01.0."}]}').saveas("w.svg")
assert "<svg" in open("w.svg").read()
from quine_mccluskey import qm
print("qm:", qm.QuineMcCluskey().simplify([1, 3, 5, 7]))
print("SMOKE OK")
PY
