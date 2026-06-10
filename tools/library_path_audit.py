#!/usr/bin/env python3
"""Compare documented and implemented libmxsml search paths."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


PATH_RE = re.compile(r'"/opt/[^"]*libmxsml\.so"')


def extract_paths(text: str) -> list[str]:
    return sorted({match.strip('"') for match in PATH_RE.findall(text)})


def build(repo_root: Path) -> dict[str, object]:
    code_paths = extract_paths((repo_root / "pymxsml" / "mxsml.py").read_text(encoding="utf-8"))
    readme_paths = extract_paths((repo_root / "README.md").read_text(encoding="utf-8"))
    undocumented = [path for path in code_paths if path not in readme_paths]
    stale = [path for path in readme_paths if path not in code_paths]
    return {
        "code_path_count": len(code_paths),
        "readme_path_count": len(readme_paths),
        "undocumented_paths": undocumented,
        "stale_readme_paths": stale,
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
