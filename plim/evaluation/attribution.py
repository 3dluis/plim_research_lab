"""Authorship attribution with leave-one-work-out (LOWO) evaluation.

Each fold holds out *all* chunks of one work; the model is fitted on the remaining works.
This prevents a classifier from recognising a work (its characters, topic, edition
artifacts) instead of an author. An author with a single work can never be predicted
correctly under LOWO when it is held out unless the model generalises from nothing,
so such authors are excluded from LOWO and reported separately.

Feature views:
* ``mfw``: z-scored relative frequencies of the most frequent words (fitted per fold).
* ``char``: TF-IDF of character 2-4 grams (fitted per fold).
* ``handcrafted``: LinguisticFeatureExtractor output, standardized per fold.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field

import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, balanced_accuracy_score, confusion_matrix, f1_score
from sklearn.preprocessing import StandardScaler
from sklearn.svm import LinearSVC

from plim.linguistics.lexicons import FUNCTION_WORDS, ORTHOGRAPHIC_VARIANTS
from plim.stylometry.delta import (
    ZScaler,
    author_centroids,
    mfw_vocabulary,
    nearest_centroid,
    relative_frequencies,
)


@dataclass
class Sample:
    text: str
    author: str
    work: str
    genre: str
    features: dict[str, float] = field(default_factory=dict)
    unit: str = ""  # chapter/block id for single-work authors; "" means the whole work


@dataclass
class AttributionResult:
    method: str
    view: str
    accuracy: float
    balanced_accuracy: float
    macro_f1: float
    labels: list[str]
    confusion: list[list[int]]
    n_samples: int
    n_folds: int
    y_true: list[str]
    y_pred: list[str]
    groups: list[str]


def _fold_fn(view: str, method: str, mfw_n: int) -> Callable[[list[Sample], list[Sample]], list[str]]:
    def run(train: list[Sample], test: list[Sample]) -> list[str]:
        y = [s.author for s in train]
        if view in ("mfw", "fw", "mfw_noortho"):
            if view == "fw":
                # Closed-class function words only: less sensitive to topic than open MFW lists.
                vocab = list(dict.fromkeys(FUNCTION_WORDS))
            else:
                vocab = mfw_vocabulary([s.text for s in train], mfw_n)
                if view == "mfw_noortho":
                    # Ablation: drop tokens whose spelling varies across 19th-c. editions.
                    vocab = [w for w in vocab if w not in ORTHOGRAPHIC_VARIANTS]
            xtr = relative_frequencies([s.text for s in train], vocab)
            xte = relative_frequencies([s.text for s in test], vocab)
            sc = ZScaler.fit(xtr)
            xtr, xte = sc.transform(xtr), sc.transform(xte)
            if method in ("burrows_delta", "cosine_delta"):
                return nearest_centroid(xte, author_centroids(xtr, y), metric=method)
        elif view == "char":
            vec = TfidfVectorizer(
                analyzer="char_wb", ngram_range=(2, 4), min_df=2, sublinear_tf=True, max_features=20000
            )
            xtr = vec.fit_transform([s.text.lower() for s in train])
            xte = vec.transform([s.text.lower() for s in test])
        elif view == "handcrafted":
            keys = sorted(k for k in train[0].features if k != "n_tokens")
            xtr = np.array([[s.features.get(k, 0.0) for k in keys] for s in train])
            xte = np.array([[s.features.get(k, 0.0) for k in keys] for s in test])
            sc2 = StandardScaler().fit(xtr)
            xtr, xte = sc2.transform(xtr), sc2.transform(xte)
        else:
            raise ValueError(view)
        if method == "logreg":
            clf = LogisticRegression(max_iter=2000, class_weight="balanced")
        elif method == "svm":
            clf = LinearSVC(class_weight="balanced")
        elif method == "random_forest":
            clf = RandomForestClassifier(n_estimators=300, class_weight="balanced", random_state=0)
        else:
            raise ValueError(method)
        clf.fit(xtr, y)
        return list(clf.predict(xte))

    return run


def lowo_evaluate(samples: list[Sample], view: str, method: str, mfw_n: int = 300) -> AttributionResult:
    works_per_author: dict[str, set[str]] = {}
    for s in samples:
        works_per_author.setdefault(s.author, set()).add(s.work)
    eligible = [s for s in samples if len(works_per_author[s.author]) >= 2]
    works = sorted({(s.author, s.work) for s in eligible})
    fn = _fold_fn(view, method, mfw_n)
    y_true: list[str] = []
    y_pred: list[str] = []
    groups: list[str] = []
    for author, work in works:
        test = [s for s in eligible if s.work == work and s.author == author]
        train = [s for s in samples if not (s.work == work and s.author == author)]
        y_pred.extend(fn(train, test))
        y_true.extend(s.author for s in test)
        groups.extend(f"{author}::{work}" for _ in test)
    labels = sorted(set(y_true) | set(y_pred))
    return AttributionResult(
        method=method,
        view=view,
        accuracy=float(accuracy_score(y_true, y_pred)),
        balanced_accuracy=float(balanced_accuracy_score(y_true, y_pred)),
        macro_f1=float(
            f1_score(y_true, y_pred, average="macro", labels=sorted(set(y_true)), zero_division=0)
        ),
        labels=labels,
        confusion=confusion_matrix(y_true, y_pred, labels=labels).tolist(),
        n_samples=len(y_true),
        n_folds=len(works),
        y_true=y_true,
        y_pred=y_pred,
        groups=groups,
    )


def permuted_labels(samples: list[Sample], seed: int) -> list[Sample]:
    """Shuffle author labels at the work level (keeps chunk-work structure intact)."""
    rng = np.random.default_rng(seed)
    works = sorted({(s.author, s.work) for s in samples})
    shuffled = [a for a, _ in works]
    rng.shuffle(shuffled)
    mapping = {w: shuffled[i] for i, w in enumerate(works)}
    return [Sample(s.text, mapping[(s.author, s.work)], s.work, s.genre, s.features, s.unit) for s in samples]
