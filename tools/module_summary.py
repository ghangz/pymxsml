#!/usr/bin/env python3
"""Summarize pymxsml modules by classes, functions, and constants."""

from __future__ import annotations

import argparse
import ast
import json
from pathlib import Path


def summarize_module(path: Path) -> dict[str, object]:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    functions = 0
    classes = 0
    constants = 0
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            functions += 1
        elif isinstance(node, ast.ClassDef):
            classes += 1
        elif isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id.isupper():
                    constants += 1
    return {
        "module": path.name,
        "function_count": functions,
        "class_count": classes,
        "constant_count": constants,
    }


def build(repo_root: Path) -> dict[str, object]:
    package_root = repo_root / "pymxsml"
    modules = [summarize_module(path) for path in sorted(package_root.glob("*.py")) if path.name != "__init__.py"]
    return {"module_count": len(modules), "modules": modules}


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
