#!/usr/bin/env python3
"""Legacy compatibility entry point: validate and copy without flattening SVG."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

from validate_svg import validate


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_svg", type=Path)
    parser.add_argument("output_svg", type=Path)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    errors, warnings, _ = validate(args.input_svg)
    for message in warnings:
        print(f"WARNING: {message}")
    if errors:
        for message in errors:
            print(f"ERROR: {message}")
        return 1
    args.output_svg.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(args.input_svg, args.output_svg)
    print("Validated and copied without flattening editable SVG structure.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
