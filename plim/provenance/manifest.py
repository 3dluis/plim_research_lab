"""Manifest loading, hashing and validation."""

from __future__ import annotations

import hashlib
import json
from collections.abc import Iterable
from pathlib import Path

from pydantic import ValidationError

from plim.paths import DOCUMENTS_MANIFEST, ROOT
from plim.schemas import DocumentRecord


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def load_manifest(path: Path = DOCUMENTS_MANIFEST) -> list[DocumentRecord]:
    records: list[DocumentRecord] = []
    if not path.exists():
        return records
    for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        try:
            records.append(DocumentRecord.model_validate(json.loads(line)))
        except (json.JSONDecodeError, ValidationError) as exc:
            raise ValueError(f"{path}:{lineno}: invalid manifest record: {exc}") from exc
    return records


def write_manifest(records: Iterable[DocumentRecord], path: Path = DOCUMENTS_MANIFEST) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        for rec in records:
            fh.write(json.dumps(rec.model_dump(), ensure_ascii=False) + "\n")


def validate_manifest(
    records: list[DocumentRecord], root: Path = ROOT, check_files: bool = True
) -> list[str]:
    """Return a list of human-readable problems. An empty list means the manifest is consistent."""
    problems: list[str] = []
    seen: set[str] = set()
    for rec in records:
        if rec.document_id in seen:
            problems.append(f"duplicate document_id {rec.document_id}")
        seen.add(rec.document_id)
        if rec.processing_status == "allowed" and rec.copyright_status != "public_domain":
            problems.append(f"{rec.document_id}: allowed but copyright_status={rec.copyright_status}")
        if rec.copyright_status == "protected" and rec.processing_status != "blocked":
            problems.append(f"{rec.document_id}: protected work must be blocked")
        if rec.processing_status == "allowed":
            if not rec.file_path:
                problems.append(f"{rec.document_id}: allowed record without file_path")
                continue
            if check_files:
                fp = root / rec.file_path
                if not fp.exists():
                    problems.append(f"{rec.document_id}: missing file {rec.file_path}")
                elif rec.sha256 and sha256_file(fp) != rec.sha256:
                    problems.append(f"{rec.document_id}: sha256 mismatch for {rec.file_path}")
    return problems
