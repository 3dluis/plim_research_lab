#!/usr/bin/env python3
"""Validate LinkedIn drafts of the series (publications/linkedin/NN-*/draft.{es,en}.md).

Rules (editorial_guidelines.md):
* the whole file is the post; its length (stripped) must be <= 2500 characters
  (title, spaces, links and hashtags included); 1800-2300 is the target (warning otherwise);
* 5-8 hashtags;
* the repository link is present;
* each draft has its pair in the other language.
Exit code 1 on any error; warnings do not fail.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "publications" / "linkedin"
MAX_CHARS, TARGET = 2500, (1800, 2300)
HASHTAG = re.compile(r"(?<![\w#])#[^\s#.,;:!?()]+")
REPO = "github.com/3dluis/plim_research_lab"


def check_text(text: str) -> tuple[list[str], list[str], dict]:
    body = text.strip()
    n = len(body)
    tags = HASHTAG.findall(body)
    errors, warnings = [], []
    if n > MAX_CHARS:
        errors.append(f"{n} characters > {MAX_CHARS}")
    elif not TARGET[0] <= n <= TARGET[1]:
        warnings.append(f"{n} characters outside the {TARGET[0]}-{TARGET[1]} target")
    if not 5 <= len(tags) <= 8:
        errors.append(f"{len(tags)} hashtags (expected 5-8)")
    if REPO not in body:
        errors.append("repository link missing")
    return errors, warnings, {"chars": n, "hashtags": len(tags)}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    report: dict[str, dict] = {}
    failed = False
    for draft in sorted(BASE.glob("[0-9][0-9]-*/draft.*.md")):
        lang = draft.name.split(".")[1]
        other = draft.with_name(f"draft.{'en' if lang == 'es' else 'es'}.md")
        errors, warnings, stats = check_text(draft.read_text(encoding="utf-8"))
        if not other.exists():
            errors.append(f"missing pair {other.name}")
        rel = str(draft.relative_to(ROOT))
        report[rel] = {**stats, "errors": errors, "warnings": warnings}
        failed |= bool(errors)
    if args.json:
        print(json.dumps(report, indent=1, ensure_ascii=False))
    else:
        for rel, r in report.items():
            status = "FAIL" if r["errors"] else ("WARN" if r["warnings"] else "OK")
            print(
                f"{status:4} {rel}: {r['chars']} chars, {r['hashtags']} hashtags {r['errors'] + r['warnings']}"
            )
        print(f"drafts={len(report)} failed={sum(1 for r in report.values() if r['errors'])}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
