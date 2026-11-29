"""Pydantic schemas for provenance records and authors.

The document record mirrors the provenance template defined in the research protocol
(section 6). Extra fields are rejected so that a typo in a manifest fails loudly instead
of silently dropping provenance information.
"""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

CopyrightStatus = Literal["public_domain", "protected", "pending_verification"]
ProcessingStatus = Literal["allowed", "blocked", "pending"]
AuthenticationStatus = Literal["verified_repository", "attributed_secondary", "pending", "doubtful"]
UnitType = Literal["work", "chapter", "poem", "letter", "document"]
# primary: main identity evaluation; complementary: separate experiments (e.g. editorially
# mediated texts); collation_witness: second copy of an edition, never an independent sample;
# control: same-genre/same-period authors used to separate author from genre and period.
CorpusRole = Literal["primary", "complementary", "collation_witness", "control"]


class DocumentRecord(BaseModel):
    model_config = ConfigDict(extra="forbid")

    document_id: str
    author_id: str
    title: str
    work_id: str
    unit_type: UnitType = "work"
    publication_year: int | None = None
    edition_year: int | None = None
    language: str = "es"
    genre: str
    source_url: str | None = None
    repository: str | None = None
    copyright_status: CopyrightStatus = "pending_verification"
    copyright_rationale: str | None = None
    license: str | None = None
    access_date: str | None = None
    authentication_status: AuthenticationStatus = "pending"
    authentication_notes: str | None = None
    sha256: str | None = None  # null for catalogue-only records
    extracted_sha256: str | None = None
    word_count: int | None = None
    ocr_required: bool | Literal["unknown"] = "unknown"
    ocr_quality: str | None = None
    contains_third_party_material: bool | Literal["unknown"] = "unknown"
    processing_status: ProcessingStatus = "pending"
    corpus_role: CorpusRole = "primary"
    file_path: str | None = None
    notes: str | None = None


class AuthorRecord(BaseModel):
    model_config = ConfigDict(extra="forbid")

    author_id: str
    full_name: str
    birth_year: int
    death_year: int
    nationality: str
    historical_period: str
    genres_of_interest: list[str] = Field(default_factory=list)
    candidate_works: list[str] = Field(default_factory=list)
    copyright_assessment: str
    processing_policy: ProcessingStatus
    notes: str | None = None
