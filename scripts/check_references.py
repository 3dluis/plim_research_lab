#!/usr/bin/env python3
"""Bibliography consistency: every BibTeX entry has a key, title and year; every DOI in
references.bib appears in literature_matrix.csv with a verified status; no row marked
not_found or unverified is present in references.bib. Network verification of DOIs is done
during the citation check of the review process, not in CI (no external calls by default)."""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    bib = (ROOT / "research" / "references.bib").read_text(encoding="utf-8")
    rows = list(csv.DictReader((ROOT / "research" / "literature_matrix.csv").open(encoding="utf-8")))
    status = {r["doi"].lower().strip(): r["verification_status"] for r in rows if r.get("doi", "").strip()}
    entries = re.findall(r"@\w+\{([^,]+),(.*?)\n\}", bib, re.S)
    errors = []
    for key, body in entries:
        if not re.search(r"\btitle\s*=", body):
            errors.append(f"{key}: no title")
        if not re.search(r"\byear\s*=", body):
            errors.append(f"{key}: no year")
        m = re.search(r"\bdoi\s*=\s*[{\"]([^}\"]+)", body, re.I)
        if m:
            doi = m.group(1).lower().strip()
            st = status.get(doi)
            if st is None:
                errors.append(f"{key}: DOI {doi} not in literature_matrix.csv")
            elif st in ("not_found", "unverified"):
                errors.append(f"{key}: DOI {doi} has status {st}")
    for e in errors:
        print("REFERENCES:", e)
    print(f"bib_entries={len(entries)} matrix_rows={len(rows)} errors={len(errors)}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
