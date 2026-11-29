"""Canonical repository paths. Everything is resolved relative to the repo root."""

from __future__ import annotations

import os
from pathlib import Path

ROOT = Path(os.environ.get("PLIM_ROOT", Path(__file__).resolve().parents[1]))
CONFIGS = ROOT / "configs"
DATASETS = ROOT / "datasets"
MANIFESTS = DATASETS / "manifests"
RAW = DATASETS / "raw"
DIPLOMATIC = DATASETS / "diplomatic"
NORMALIZED = DATASETS / "normalized"
SPLITS = {name: DATASETS / name for name in ("train", "validation", "test")}
GENERATED = DATASETS / "generated"
RESULTS = ROOT / "results"
DOCUMENTS_MANIFEST = MANIFESTS / "documents.jsonl"
INTEGRITY_REGISTRY = MANIFESTS / "integrity_registry.json"
SPLIT_MANIFEST = MANIFESTS / "splits.json"
