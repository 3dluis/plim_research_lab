import pytest
from pydantic import ValidationError

from plim.copyright.policy import can_process_locally, can_send_to_external_provider, public_domain_by_term
from plim.preprocessing.split import leakage_check, split_by_work
from plim.schemas import DocumentRecord


def rec(i, author="a", work=None, **kw):
    base = dict(
        document_id=f"d{i}",
        author_id=author,
        title="t",
        work_id=work or f"w{i}",
        genre="ensayo",
        copyright_status="public_domain",
        processing_status="allowed",
        word_count=1000,
    )
    base.update(kw)
    return DocumentRecord(**base)


def test_chapters_of_one_work_never_split():
    recs = [rec(i, work="cosas_anejas") for i in range(10)] + [rec(100 + i) for i in range(5)]
    res = split_by_work(recs)
    assert leakage_check(recs, res) == []
    assert len({res.split_of(r) for r in recs if r.work_id == "cosas_anejas"}) == 1


def test_split_is_deterministic_and_covers_all_splits():
    recs = [rec(i) for i in range(10)]
    a, b = split_by_work(recs, seed=1), split_by_work(recs, seed=1)
    assert a.assignment == b.assignment
    assert set(a.assignment.values()) == {"train", "validation", "test"}


def test_insufficient_works_flagged():
    res = split_by_work([rec(1), rec(2)])
    assert res.warnings and set(res.assignment.values()) == {"train"}


def test_copyright_gate():
    assert public_domain_by_term(1901, 2026) and not public_domain_by_term(2001, 2026)
    assert can_process_locally(rec(1)).allowed
    assert not can_process_locally(rec(2, copyright_status="protected", processing_status="blocked")).allowed
    assert not can_process_locally(rec(3, copyright_status="pending_verification")).allowed
    assert not can_send_to_external_provider(rec(4, authentication_status="pending")).allowed
    assert can_send_to_external_provider(
        rec(5, authentication_status="verified_repository", contains_third_party_material=False)
    ).allowed


def test_manifest_rejects_unknown_fields():
    with pytest.raises(ValidationError):
        DocumentRecord(document_id="x", author_id="a", title="t", work_id="w", genre="g", typo_field=1)
