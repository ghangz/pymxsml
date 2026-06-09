#!/usr/bin/env python3
"""List pymxsml demo scripts and their runnable commands."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def discover(root: Path) -> list[dict[str, str]]:
    demos = []
    for path in sorted((root / "demo").glob("*.py")):
        demos.append(
            {
                "name": path.stem,
                "path": path.relative_to(root).as_posix(),
                "command": f"python {path.relative_to(root).as_posix()}",
            }
        )
    return demos


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="repository root")
    parser.add_argument("--output", type=Path, help="write JSON report to this path")
    args = parser.parse_args()

    demos = discover(args.root)
    payload = {"demo_count": len(demos), "demos": demos}
    text = json.dumps(payload, indent=2, ensure_ascii=False)
    if args.output:
        args.output.write_text(text + "\n", encoding="utf-8")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
