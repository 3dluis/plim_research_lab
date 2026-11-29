#!/usr/bin/env python3
"""Validate dataset manifests without requiring corpus files (CI has no texts).

Schema and policy checks always run; file and hash checks run only for files present.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from plim.provenance.manifest import load_manifest, validate_manifest  # noqa: E402


def main() -> int:
    recs = load_manifest()
    problems = [p for p in validate_manifest(recs) if "missing file" not in p]
    for p in problems:
        print("MANIFEST:", p)
    print(f"records={len(recs)} problems={len(problems)}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
