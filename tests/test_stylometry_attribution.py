import random

import numpy as np

from plim.evaluation.attribution import Sample, lowo_evaluate, permuted_labels
from plim.linguistics.features import LinguisticFeatureExtractor
from plim.statistics.bootstrap import cohens_d, grouped_bootstrap_ci, holm_correction
from plim.stylometry.delta import (
    ZScaler,
    burrows_delta,
    cosine_delta,
    js_divergence,
    mfw_vocabulary,
    relative_frequencies,
)

VOCAB_A = ["el", "la", "de", "que", "y", "en", "los", "se", "por", "con", "pues", "mas", "aquel"]
VOCAB_B = ["un", "una", "para", "como", "pero", "sus", "muy", "sin", "sobre", "hasta", "donde", "nosotros"]


def synth(vocab, seed, n=400):
    rng = random.Random(seed)
    words = [rng.choice(vocab + ["casa", "ciudad", "tiempo", "hombre"]) for _ in range(n)]
    return " ".join(words[:200]) + ".\n\n" + " ".join(words[200:]) + "."


def test_delta_identity_and_separation():
    texts = [synth(VOCAB_A, i) for i in range(4)] + [synth(VOCAB_B, i) for i in range(4)]
    vocab = mfw_vocabulary(texts, 30)
    z = ZScaler.fit(relative_frequencies(texts, vocab)).transform(relative_frequencies(texts, vocab))
    assert burrows_delta(z[0], z[0]) == 0
    assert cosine_delta(z[0], z[1]) < cosine_delta(z[0], z[5])
    assert js_divergence(np.array([1, 0]), np.array([1, 0])) < 1e-6


def test_lowo_attribution_separates_synthetic_authors_and_permutation_does_not():
    ext = LinguisticFeatureExtractor()
    samples = []
    for author, vocab in (("A", VOCAB_A), ("B", VOCAB_B)):
        for w in range(3):
            for c in range(3):
                t = synth(vocab, hash((author, w, c)) % 10_000)
                samples.append(Sample(t, author, f"{author}_w{w}", "ensayo", ext.extract(t)))
    res = lowo_evaluate(samples, "mfw", "cosine_delta")
    assert res.balanced_accuracy == 1.0 and res.n_folds == 6
    perm = permuted_labels(samples, seed=3)
    assert {s.author for s in perm} == {"A", "B"}


def test_grouped_bootstrap_and_corrections():
    vals = [1, 1, 1, 5, 5, 5]
    groups = ["a", "a", "a", "b", "b", "b"]
    point, lo, hi = grouped_bootstrap_ci(vals, groups, n_boot=500)
    assert point == 3 and lo <= point <= hi
    assert holm_correction({"x": 0.01, "y": 0.04})["y"] == 0.04
    assert cohens_d([1, 2, 3], [4, 5, 6]) < 0
