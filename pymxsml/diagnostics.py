"""Diagnostics helpers for pymxsml runtime environments."""

from __future__ import annotations

import ctypes.util
import json
import os
import platform
import sys
from pathlib import Path
from typing import Iterable, List


DEFAULT_LIBRARY_PATHS = (
    "/opt/mxdriver/lib/libmxsml.so",
    "/opt/maca/lib/libmxsml.so",
    "/opt/mxn100/lib/libmxsml.so",
)


def _split_path(value: str) -> Iterable[str]:
    for item in value.split(os.pathsep):
        item = item.strip()
        if item:
            yield item


def collect_library_candidates() -> List[dict]:
    candidates = []
    seen = set()
    for env_name in ("MXSML_LIBRARY_PATH", "LD_LIBRARY_PATH"):
        for item in _split_path(os.environ.get(env_name, "")):
            path = item if item.endswith(".so") else os.path.join(item, "libmxsml.so")
            if path not in seen:
                seen.add(path)
                candidates.append({"path": path, "source": env_name, "exists": Path(path).exists()})

    discovered = ctypes.util.find_library("mxsml")
    if discovered and discovered not in seen:
        seen.add(discovered)
        candidates.append({"path": discovered, "source": "ctypes.util.find_library", "exists": True})

    for path in DEFAULT_LIBRARY_PATHS:
        if path not in seen:
            seen.add(path)
            candidates.append({"path": path, "source": "default", "exists": Path(path).exists()})
    return candidates


def build_diagnostic_report() -> dict:
    candidates = collect_library_candidates()
    selected = next((item["path"] for item in candidates if item["exists"]), None)
    return {
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "executable": sys.executable,
        "library_found": selected is not None,
        "selected_library": selected,
        "candidates": candidates,
    }


def main(argv=None) -> int:
    report = build_diagnostic_report()
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["library_found"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
