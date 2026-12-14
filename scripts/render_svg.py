#!/usr/bin/env python3
"""Render an SVG file to PNG using the optional CairoSVG package."""
from __future__ import annotations
import argparse
import sys
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("svg", type=Path)
    parser.add_argument("png", type=Path)
    parser.add_argument("--width", type=int, default=1920)
    parser.add_argument("--height", type=int, default=1080)
    args = parser.parse_args()
    if not args.svg.is_file():
        print(f"ERROR: SVG file not found: {args.svg}")
        return 2
    try:
        import cairosvg
    except ImportError:
        print("ERROR: CairoSVG is required. Install with: python -m pip install cairosvg")
        return 2
    if args.width <= 0 or args.height <= 0:
        print("ERROR: width and height must be positive integers.")
        return 2
    try:
        cairosvg.svg2png(
            url=str(args.svg),
            write_to=str(args.png),
            output_width=args.width,
            output_height=args.height,
        )
    except Exception as exc:  # CairoSVG exposes several renderer exceptions.
        print(f"ERROR: rendering failed: {exc}")
        return 1
    print(f"Rendered {args.png} ({args.width}x{args.height}).")
    print("Inspect the PNG for font fallback, glyph correctness, clipping, and overlap.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
