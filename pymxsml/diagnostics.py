"""Diagnostics helpers for locating the MXSML runtime library."""

from __future__ import annotations

import ctypes.util
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List, Optional


DEFAULT_LIBRARY_PATHS = (
    "/opt/mxdriver/lib/libmxsml.so",
    "/opt/maca/lib/libmxsml.so",
    "/opt/mxn100/lib/libmxsml.so",
)


@dataclass(frozen=True)
class LibraryCandidate:
    path: str
    source: str
    exists: bool


def _split_library_path(value: str) -> Iterable[str]:
    for item in value.split(os.pathsep):
        item = item.strip()
        if item:
            yield item


def iter_mxsml_library_candidates() -> List[LibraryCandidate]:
    """Return candidate locations for ``libmxsml.so`` in lookup order."""

    candidates: List[LibraryCandidate] = []
    seen = set()

    for env_name in ("MXSML_LIBRARY_PATH", "LD_LIBRARY_PATH"):
        value = os.environ.get(env_name, "")
        for item in _split_library_path(value):
            path = item if item.endswith(".so") else os.path.join(item, "libmxsml.so")
            if path not in seen:
                seen.add(path)
                candidates.append(LibraryCandidate(path, env_name, Path(path).exists()))

    discovered = ctypes.util.find_library("mxsml")
    if discovered and discovered not in seen:
        seen.add(discovered)
        candidates.append(LibraryCandidate(discovered, "ctypes.util.find_library", True))

    for path in DEFAULT_LIBRARY_PATHS:
        if path not in seen:
            seen.add(path)
            candidates.append(LibraryCandidate(path, "default", Path(path).exists()))

    return candidates


def find_mxsml_library() -> Optional[str]:
    """Return the first visible MXSML library path, if one can be found."""

    for candidate in iter_mxsml_library_candidates():
        if candidate.exists:
            return candidate.path
    return None


def build_diagnostic_report() -> dict:
    """Build a small JSON-serializable report for issue templates and CI logs."""

    candidates = iter_mxsml_library_candidates()
    return {
        "library_found": any(item.exists for item in candidates),
        "selected_library": find_mxsml_library(),
        "candidates": [
            {"path": item.path, "source": item.source, "exists": item.exists}
            for item in candidates
        ],
    }
