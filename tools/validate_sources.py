#!/usr/bin/env python3
"""Sanity checks for RFAST renderer staging; does not claim binary integration is complete."""
from __future__ import annotations
import importlib.util
import platform
import sys
from pathlib import Path


def main() -> int:
    print(f"python={sys.version.split()[0]}")
    print(f"platform={platform.platform()}")
    print(f"machine={platform.machine()}")
    spec = importlib.util.find_spec("pptx")
    print(f"python_pptx={'available' if spec else 'missing'}")
    missing = []
    if not spec:
        missing.append("python-pptx")
    if sys.version_info < (3, 12):
        print("warning: target baseline is Python 3.12")
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
