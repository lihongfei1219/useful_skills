#!/usr/bin/env python3
"""Validate a reconstructed SVG without changing or flattening its artwork."""

from __future__ import annotations

import argparse
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

SVG_NS = "http://www.w3.org/2000/svg"
XLINK_NS = "http://www.w3.org/1999/xlink"
URL_REF_RE = re.compile(r"url\(\s*['\"]?#([^)'\"\s]+)['\"]?\s*\)")
NUMBER_RE = re.compile(r"^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?(?:px)?$")


def local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("svg", type=Path, help="Canonical SVG to validate")
    return parser.parse_args()


def numeric(value: str | None) -> float | None:
    if value is None or not NUMBER_RE.fullmatch(value.strip()):
        return None
    return float(value.strip().removesuffix("px"))


def href_value(element: ET.Element) -> str | None:
    return element.get("href") or element.get(f"{{{XLINK_NS}}}href")


def validate(path: Path) -> tuple[list[str], list[str], Counter[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    try:
        raw = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return ["file is not valid UTF-8"], warnings, Counter()
    except OSError as exc:
        return [f"cannot read file: {exc}"], warnings, Counter()

    if "base64" in raw.lower() or "data:image/" in raw.lower():
        errors.append("embedded base64 or data-image payload is forbidden")
    if "@import" in raw.lower():
        errors.append("external CSS imports are forbidden")

    try:
        root = ET.fromstring(raw)
    except ET.ParseError as exc:
        return [f"XML parse error: {exc}"], warnings, Counter()

    if local_name(root.tag) != "svg":
        errors.append("root element must be <svg>")
    if not root.tag.startswith(f"{{{SVG_NS}}}"):
        errors.append("root <svg> must declare xmlns='http://www.w3.org/2000/svg'")

    width = numeric(root.get("width"))
    height = numeric(root.get("height"))
    if width is None or width <= 0:
        errors.append("root <svg> must have a positive numeric width")
    if height is None or height <= 0:
        errors.append("root <svg> must have a positive numeric height")

    view_box = root.get("viewBox")
    if not view_box:
        errors.append("root <svg> must have a viewBox")
    else:
        try:
            values = [float(part) for part in re.split(r"[\s,]+", view_box.strip())]
            if len(values) != 4 or values[2] <= 0 or values[3] <= 0:
                raise ValueError
            if width is not None and abs(values[2] - width) > 1e-6:
                errors.append("viewBox width must match the explicit SVG width")
            if height is not None and abs(values[3] - height) > 1e-6:
                errors.append("viewBox height must match the explicit SVG height")
        except ValueError:
            errors.append("viewBox must contain four valid numbers with positive width and height")

    elements = list(root.iter())
    counts = Counter(local_name(element.tag) for element in elements)
    forbidden = {"image", "foreignObject"}
    for element in elements:
        name = local_name(element.tag)
        if name in forbidden:
            errors.append(f"forbidden <{name}> element is present")
        href = href_value(element)
        if href and not href.startswith("#"):
            errors.append(f"external href is forbidden on <{name}>: {href}")

    ids = [element.get("id") for element in elements if element.get("id")]
    duplicates = sorted(item for item, count in Counter(ids).items() if count > 1)
    if duplicates:
        errors.append("duplicate id values: " + ", ".join(duplicates))
    known_ids = set(ids)

    for element in elements:
        name = local_name(element.tag)
        if name == "marker" and element.get("markerUnits") != "userSpaceOnUse":
            marker_id = element.get("id", "<unnamed>")
            errors.append(f"marker {marker_id} must set markerUnits='userSpaceOnUse'")
        for attr_name, attr_value in element.attrib.items():
            for ref in URL_REF_RE.findall(attr_value):
                if ref not in known_ids:
                    errors.append(f"{attr_name} references missing id #{ref}")
        if name == "style" and element.text:
            for ref in URL_REF_RE.findall(element.text):
                if ref not in known_ids:
                    errors.append(f"style references missing id #{ref}")

    major_groups = [element for element in elements if local_name(element.tag) == "g"]
    unnamed_groups = sum(1 for element in major_groups if not element.get("id"))
    if major_groups and unnamed_groups == len(major_groups):
        warnings.append("all <g> elements are unnamed; use semantic IDs for major modules")
    if counts["text"] == 0 and counts["path"] > 0:
        warnings.append("SVG contains paths but no editable <text>; verify that source text was not outlined")
    if counts["rect"] == 0:
        warnings.append("no <rect> found; verify that a source-sized background is present when required")

    return errors, warnings, counts


def main() -> int:
    args = parse_args()
    errors, warnings, counts = validate(args.svg)
    for message in errors:
        print(f"ERROR: {message}", file=sys.stderr)
    for message in warnings:
        print(f"WARNING: {message}", file=sys.stderr)
    if errors:
        print(f"Validation failed: {len(errors)} error(s), {len(warnings)} warning(s).", file=sys.stderr)
        return 1
    editable = sum(count for name, count in counts.items() if name not in {"svg", "defs", "style"})
    print(f"Validation passed: {editable} editable/native element(s), {len(warnings)} warning(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
