"""Copyright gate.

Two different questions are kept apart on purpose:

* ``can_process_locally``: may the document enter the local stylometric pipeline?
* ``can_send_to_external_provider``: may its text be placed in a prompt sent to a
  commercial LLM API? This is stricter: it requires public-domain status *and*
  a verified (or at least secondary) attribution, and is never true for blocked records.

Public access is not public domain. A record that is merely downloadable but has
``copyright_status == "pending_verification"`` is not processed.
"""

from __future__ import annotations

from dataclasses import dataclass

from plim.schemas import DocumentRecord

# Dominican Law 65-00, art. 21, as amended by Law 424-06, art. 36: life of the author + 70
# years, counted from 1 January after death (art. 28). The original 2000 text said 50 years. The rule is applied
# conservatively as a screening heuristic; it is not legal advice and edition-level
# rights (prologues, notes, critical apparatus, modern translations) are checked
# separately through ``contains_third_party_material``.
TERM_YEARS_AFTER_DEATH = 70


@dataclass(frozen=True)
class GateDecision:
    allowed: bool
    reason: str


def public_domain_by_term(death_year: int, current_year: int) -> bool:
    """True when the protection term after death has fully elapsed (counted from 1 January)."""
    return current_year > death_year + TERM_YEARS_AFTER_DEATH


def can_process_locally(record: DocumentRecord) -> GateDecision:
    if record.processing_status == "blocked":
        return GateDecision(False, "processing_status=blocked")
    if record.copyright_status != "public_domain":
        return GateDecision(False, f"copyright_status={record.copyright_status}")
    if record.authentication_status == "doubtful":
        return GateDecision(False, "authentication_status=doubtful")
    if record.processing_status != "allowed":
        return GateDecision(False, f"processing_status={record.processing_status}")
    return GateDecision(True, "public_domain and allowed")


def can_send_to_external_provider(record: DocumentRecord) -> GateDecision:
    local = can_process_locally(record)
    if not local.allowed:
        return local
    if record.authentication_status not in ("verified_repository", "attributed_secondary"):
        return GateDecision(False, f"authentication_status={record.authentication_status}")
    if record.contains_third_party_material is True:
        return GateDecision(False, "edition contains third-party material; send only cleaned author text")
    return GateDecision(True, "public_domain, attributed, no known third-party material")
