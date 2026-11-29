"""Work-level train/validation/test split.

Units are assigned by ``work_id``, never by fragment, so chapters of one work cannot
land on both sides of the evaluation boundary. The assignment is deterministic given
the seed and is recorded in ``datasets/manifests/splits.json``.

When an author has fewer than three independent works the split cannot satisfy
60/20/20 without leakage. In that case the author is flagged ``insufficient_works`` and
all of its works go to train; evaluation for that author must use leave-one-work-out
or chapter-level designs with an explicit dependence warning.
"""

from __future__ import annotations

import hashlib
from collections import defaultdict
from dataclasses import dataclass, field

from plim.schemas import DocumentRecord


@dataclass
class SplitResult:
    assignment: dict[str, str]  # work_id -> split
    warnings: list[str] = field(default_factory=list)

    def split_of(self, rec: DocumentRecord) -> str:
        return self.assignment[f"{rec.author_id}::{rec.work_id}"]


def _rank(seed: int, key: str) -> str:
    return hashlib.sha256(f"{seed}:{key}".encode()).hexdigest()


def split_by_work(
    records: list[DocumentRecord], ratios: tuple[float, float, float] = (0.6, 0.2, 0.2), seed: int = 20261129
) -> SplitResult:
    words: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    for r in records:
        words[r.author_id][r.work_id] += r.word_count or 0
    assignment: dict[str, str] = {}
    warnings: list[str] = []
    for author, works in sorted(words.items()):
        ids = sorted(works, key=lambda w: _rank(seed, f"{author}::{w}"))
        if len(ids) < 3:
            warnings.append(f"{author}: insufficient_works ({len(ids)}); all assigned to train")
            for w in ids:
                assignment[f"{author}::{w}"] = "train"
            continue
        n = len(ids)
        n_test = max(1, round(n * ratios[2]))
        n_val = max(1, round(n * ratios[1]))
        n_train = n - n_test - n_val
        if n_train < 1:
            n_val, n_train = 0, n - n_test
            warnings.append(f"{author}: only {n} works; validation set empty")
        for i, w in enumerate(ids):
            split = "train" if i < n_train else ("validation" if i < n_train + n_val else "test")
            assignment[f"{author}::{w}"] = split
    return SplitResult(assignment, warnings)


def leakage_check(records: list[DocumentRecord], result: SplitResult) -> list[str]:
    """Every work must map to exactly one split."""
    by_work: dict[str, set[str]] = defaultdict(set)
    for r in records:
        by_work[f"{r.author_id}::{r.work_id}"].add(result.split_of(r))
    return [f"{w} appears in {sorted(s)}" for w, s in by_work.items() if len(s) > 1]
