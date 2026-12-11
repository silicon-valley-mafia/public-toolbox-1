#!/usr/bin/env python3
"""Best-effort PPTX canvas-bounds preflight using python-pptx.

Exit codes: 0 = no out-of-canvas geometry; 1 = out-of-canvas geometry; 2 = input/runtime error.
This does not prove absence of overlaps, text overflow or unsupported OOXML.
"""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path


def inspect(path: Path) -> dict:
    try:
        from pptx import Presentation
    except ImportError as exc:
        raise RuntimeError("python-pptx is required") from exc
    prs = Presentation(str(path))
    width, height = int(prs.slide_width), int(prs.slide_height)
    slides, violations = [], []
    for slide_no, slide in enumerate(prs.slides, 1):
        shapes = []
        for shape_no, shape in enumerate(slide.shapes, 1):
            left, top = int(shape.left), int(shape.top)
            sw, sh = int(shape.width), int(shape.height)
            outside = left < 0 or top < 0 or left + sw > width or top + sh > height
            item = {"slide": slide_no, "shape": shape_no, "shape_name": str(shape.name),
                    "shape_type": str(shape.shape_type),
                    "bounds_emu": {"left": left, "top": top, "right": left + sw, "bottom": top + sh},
                    "outside_canvas": outside}
            shapes.append(item)
            if outside:
                violations.append(item)
        slides.append({"slide": slide_no, "shape_count": len(shapes), "shapes": shapes})
    return {"input": str(path), "slide_count": len(prs.slides),
            "canvas_emu": {"width": width, "height": height},
            "out_of_canvas_count": len(violations), "out_of_canvas": violations,
            "slides": slides,
            "limitations": ["Does not detect text-frame overflow or clipping.",
                            "Does not detect overlap or visual collisions.",
                            "Does not validate all OOXML schema constraints.",
                            "Grouped shapes are reported as top-level group geometry only."]}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pptx", type=Path)
    parser.add_argument("--json", dest="json_path", type=Path)
    args = parser.parse_args()
    if not args.pptx.is_file():
        parser.error(f"file not found: {args.pptx}")
    try:
        report = inspect(args.pptx)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    output = json.dumps(report, indent=2)
    if args.json_path:
        args.json_path.write_text(output + "\n", encoding="utf-8")
    print(output)
    return 1 if report["out_of_canvas_count"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
