#!/usr/bin/env python3
"""Basic structural checks for SVG technical diagrams (standard library only)."""
from __future__ import annotations
import argparse
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

SVG_NS = "{http://www.w3.org/2000/svg}"

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("svg", type=Path)
    args = parser.parse_args()
    if not args.svg.is_file():
        print(f"ERROR: file not found: {args.svg}")
        return 2
    try:
        root = ET.parse(args.svg).getroot()
    except ET.ParseError as exc:
        print(f"ERROR: invalid SVG/XML: {exc}")
        return 2
    if root.tag != f"{SVG_NS}svg":
        print("ERROR: root element is not an SVG <svg> element")
        return 2

    issues: list[str] = []
    view_box = root.attrib.get("viewBox")
    if not view_box:
        issues.append("Missing viewBox; responsive scaling may be unreliable.")
    texts = root.findall(f".//{SVG_NS}text")
    if not texts:
        issues.append("No <text> elements found; verify that labels are not baked into a raster image.")
    for index, node in enumerate(texts, start=1):
        label = "".join(node.itertext()).strip()
        if not label:
            issues.append(f"Text element #{index} is empty.")
        if not (node.attrib.get("font-family") or root.attrib.get("font-family")):
            issues.append(f"Text element #{index} has no explicit font-family.")
        if not (node.attrib.get("font-size") or root.attrib.get("font-size")):
            issues.append(f"Text element #{index} has no explicit font-size.")
    if issues:
        for issue in issues:
            print(f"WARNING: {issue}")
        print(f"Checked {len(texts)} text element(s); {len(issues)} warning(s).")
        return 1
    print(f"PASS: SVG structure and explicit typography found ({len(texts)} text element(s)).")
    print("NOTE: This script does not validate glyph coverage, text collisions, clipping, or technical semantics.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
