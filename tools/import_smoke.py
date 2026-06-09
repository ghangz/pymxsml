#!/usr/bin/env python3
"""Run import smoke checks for pymxsml modules and emit JSON."""

from __future__ import annotations

import argparse
import importlib
import json
import platform
import sys
from pathlib import Path


DEFAULT_MODULES = (
    "pymxsml",
    "pymxsml.mxsml",
    "pymxsml.mxsml_mcm",
    "pymxsml.mxsml_extension",
)


def check_modules(modules: list[str]) -> dict[str, object]:
    results = []
    for name in modules:
        try:
            importlib.import_module(name)
        except Exception as exc:  # pragma: no cover - exact loader errors vary by host
            results.append({"module": name, "ok": False, "error": f"{type(exc).__name__}: {exc}"})
        else:
            results.append({"module": name, "ok": True, "error": ""})
    return {
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "results": results,
        "success": all(item["ok"] for item in results),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--module", action="append", dest="modules", help="module to import; can be repeated")
    parser.add_argument("--output", type=Path, help="write JSON report to this path")
    args = parser.parse_args()

    report = check_modules(args.modules or list(DEFAULT_MODULES))
    text = json.dumps(report, indent=2, ensure_ascii=False)
    if args.output:
        args.output.write_text(text + "\n", encoding="utf-8")
    else:
        print(text)
    return 0 if report["success"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
