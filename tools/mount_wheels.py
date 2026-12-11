#!/usr/bin/env python3
"""Extract offline wheels into an isolated directory without invoking pip."""
from __future__ import annotations
import argparse
import sys
import zipfile
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("wheel_dir", type=Path)
    parser.add_argument("--destination", type=Path, default=Path("/app/workspace/lib"))
    parser.add_argument("--prepend", action="store_true")
    args = parser.parse_args()
    wheels = sorted(args.wheel_dir.glob("*.whl"))
    if not wheels:
        print(f"No wheels found in {args.wheel_dir}", file=sys.stderr)
        return 2
    args.destination.mkdir(parents=True, exist_ok=True)
    for wheel in wheels:
        if not zipfile.is_zipfile(wheel):
            print(f"Invalid wheel archive: {wheel}", file=sys.stderr)
            return 2
        with zipfile.ZipFile(wheel) as archive:
            archive.extractall(args.destination)
        print(f"mounted {wheel.name}")
    if args.prepend:
        print(f"import sys; sys.path.insert(0, {str(args.destination)!r})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
