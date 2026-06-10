#!/usr/bin/env python3
"""Export MXSML and MXSMLEX error constants as JSON."""

from __future__ import annotations

import argparse
import ast
import json
from pathlib import Path


def collect(path: Path, prefix: str) -> list[dict[str, object]]:
    module = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    items = []
    for node in module.body:
        if not isinstance(node, ast.Assign):
            continue
        if len(node.targets) != 1 or not isinstance(node.targets[0], ast.Name):
            continue
        name = node.targets[0].id
        if not name.startswith(prefix):
            continue
        try:
            value = ast.literal_eval(node.value)
        except Exception:
            value = None
        items.append({"name": name, "value": value})
    return items


def build(repo_root: Path) -> dict[str, object]:
    primary = collect(repo_root / "pymxsml" / "mxsml.py", "MXSML_ERROR_")
    extension = collect(repo_root / "pymxsml" / "mxsml_extension.py", "MXSMLEX_ERROR_")
    return {
        "primary_count": len(primary),
        "extension_count": len(extension),
        "primary": primary,
        "extension": extension,
    }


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
