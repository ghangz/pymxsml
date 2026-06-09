#!/usr/bin/env python3
"""Generate candidate libmxsml search paths for container validation."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path


DEFAULT_DIRS = ("/opt/mxdriver/lib", "/opt/maca/lib", "/opt/mxn100/lib")


def matrix() -> dict[str, object]:
    dirs = []
    for source, value in (("MXSML_LIBRARY_PATH", os.environ.get("MXSML_LIBRARY_PATH", "")), ("LD_LIBRARY_PATH", os.environ.get("LD_LIBRARY_PATH", ""))):
        for item in value.split(os.pathsep):
            if item:
                dirs.append({"source": source, "path": item})
    dirs.extend({"source": "default", "path": item} for item in DEFAULT_DIRS)
    return {"candidate_count": len(dirs), "candidates": [{**item, "library": str(Path(item["path"]) / "libmxsml.so")} for item in dirs]}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    text = json.dumps(matrix(), indent=2, ensure_ascii=False)
    if args.output:
        args.output.write_text(text + "\n", encoding="utf-8")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
