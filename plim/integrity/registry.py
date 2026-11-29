"""Immutability registry for protected experimental artifacts.

Protected classes (never edited by language-review or cleanup tools):
original author texts (datasets/raw, datasets/diplomatic), held-out splits
(datasets/validation, datasets/test), LLM generations (datasets/generated), registered
prompts (experiments/prompts) and computed metrics (results/metrics).

``snapshot`` records a SHA-256 per file; ``verify`` reports any file whose hash changed
or that disappeared. New files are reported as additions, which are allowed (append-only).
"""

from __future__ import annotations

import json
from pathlib import Path

from plim.paths import INTEGRITY_REGISTRY, ROOT
from plim.provenance.manifest import sha256_file

PROTECTED_DIRS = (
    "datasets/raw",
    "datasets/diplomatic",
    "datasets/validation",
    "datasets/test",
    "datasets/generated",
    "experiments/prompts",
    "results/metrics",
)


def _iter_files(root: Path) -> list[Path]:
    out: list[Path] = []
    for d in PROTECTED_DIRS:
        base = root / d
        if base.exists():
            out.extend(p for p in base.rglob("*") if p.is_file() and p.name != ".gitkeep")
    return sorted(out)


def snapshot(root: Path = ROOT, registry: Path = INTEGRITY_REGISTRY) -> dict[str, str]:
    data = {str(p.relative_to(root)): sha256_file(p) for p in _iter_files(root)}
    registry.parent.mkdir(parents=True, exist_ok=True)
    registry.write_text(json.dumps(data, indent=1, sort_keys=True), encoding="utf-8")
    return data


def verify(root: Path = ROOT, registry: Path = INTEGRITY_REGISTRY) -> dict[str, list[str]]:
    if not registry.exists():
        return {"modified": [], "missing": [], "added": [str(p.relative_to(root)) for p in _iter_files(root)]}
    recorded: dict[str, str] = json.loads(registry.read_text(encoding="utf-8"))
    current = {str(p.relative_to(root)): p for p in _iter_files(root)}
    modified = [k for k, h in recorded.items() if k in current and sha256_file(current[k]) != h]
    missing = [k for k in recorded if k not in current]
    added = [k for k in current if k not in recorded]
    return {"modified": sorted(modified), "missing": sorted(missing), "added": sorted(added)}


def is_protected(path: Path, root: Path = ROOT) -> bool:
    try:
        rel = path.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return False
    return any(rel == d or rel.startswith(d + "/") for d in PROTECTED_DIRS)
