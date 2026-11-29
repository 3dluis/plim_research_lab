import math

from plim.linguistics.features import LinguisticFeatureExtractor, mattr, mtld, ttr


def test_lexical_richness_bounds():
    toks = ["a", "b", "c", "a", "b", "c", "d", "e", "f", "g"]
    assert ttr(toks) == 0.7
    assert 0 < mattr(toks, window=5) <= 1
    assert mtld(["x"] * 50) < mtld([f"w{i}" for i in range(50)])


def test_extractor_dimensions(narrative, essay):
    ext = LinguisticFeatureExtractor()
    fn, fe = ext.extract(narrative), ext.extract(essay)
    for f in (fn, fe):
        assert all(not math.isnan(v) for v in f.values())
    assert fn["rhetorical_questions_per_k"] > 0 and fe["rhetorical_questions_per_k"] == 0
    assert fe["conn_consecutive_per_k"] > 0
    assert fn["punct_semicolon_per_k"] > 0


def test_poetic_features():
    poem = "Tierra de mis amores,\nde flores y de sol\n\ncanto tus esplendores\ncon todo el corazón."
    f = LinguisticFeatureExtractor().extract(poem, verse=True)
    assert f["verse_words_mean"] > 0
    assert f["rhyme_consonant_rate"] > 0
