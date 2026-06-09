#!/usr/bin/env python3
"""Compare two pymxsml diagnostic JSON reports."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def diff(before: Path, after: Path) -> dict[str, object]:
    left = json.loads(before.read_text(encoding="utf-8-sig"))
    right = json.loads(after.read_text(encoding="utf-8-sig"))
    return {
        "library_found_changed": left.get("library_found") != right.get("library_found"),
        "selected_library_changed": left.get("selected_library") != right.get("selected_library"),
        "before_selected_library": left.get("selected_library"),
        "after_selected_library": right.get("selected_library"),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    text = json.dumps(diff(args.before, args.after), indent=2, ensure_ascii=False)
    if args.output:
        args.output.write_text(text + "\n", encoding="utf-8")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
