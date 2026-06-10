#!/usr/bin/env python3
"""Report which pymxsml APIs are exercised by demo scripts."""

from __future__ import annotations

import argparse
import ast
import json
from pathlib import Path


def calls_in_demo(path: Path) -> list[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            names.add(node.func.id)
    return sorted(names)


def build(repo_root: Path) -> dict[str, object]:
    demo_root = repo_root / "demo"
    demos = []
    covered = set()
    for path in sorted(demo_root.glob("*.py")):
        calls = calls_in_demo(path)
        covered.update(calls)
        demos.append({"demo": path.name, "call_count": len(calls), "calls": calls})
    return {"demo_count": len(demos), "covered_call_count": len(covered), "demos": demos}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path("."))
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    text = json.dumps(build(args.repo_root), indent=2, ensure_ascii=False)
    if args.output:
        args.output.write_text(text + "\n", encoding="utf-8")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
