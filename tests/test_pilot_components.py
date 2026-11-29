import json

import pytest

from plim.evaluation.generated import _ngrams, longest_shared_ngram
from plim.experiments_plan import clean_example, ocr_noise
from plim.providers import ollama
from plim.providers.base import GenerationParams, get_provider
from plim.schemas import DocumentRecord


def test_ocr_noise_and_prompt_view():
    clean = "La educación forma ciudadanos y la ley es la autoridad impersonal."
    noisy = "A a\n\nA Y a rr\n\nolro momen- tos 1a9 b c d"
    assert ocr_noise(clean) == 0.0 and ocr_noise(noisy) > 0.3
    view = clean_example(
        "Primer párrafo con varias palabras útiles.\n\nA a\n\nSegundo párrafo con más palabras.", False
    )
    assert "A a" not in view and "Segundo" in view
    assert "Gritos de rabia" in clean_example("Gritos de rabia y espanto\nB\nQue repercuten los ecos", True)


def test_longest_shared_ngram_detects_literal_copy():
    corpus = [
        "el",
        "tiempo",
        "que",
        "ha",
        "empleado",
        "en",
        "afirmar",
        "y",
        "consolidar",
        "el",
        "falso",
        "principio",
        "de",
        "autoridad",
    ]
    ng = {n: _ngrams(corpus, n) for n in range(4, 17)}
    copy = [
        "como",
        "dijo",
        "el",
        "tiempo",
        "que",
        "ha",
        "empleado",
        "en",
        "afirmar",
        "y",
        "consolidar",
        "nada",
    ]
    assert longest_shared_ngram(copy, ng) == 9  # "el tiempo ... consolidar"
    assert longest_shared_ngram(["texto", "completamente", "nuevo", "sin", "coincidencias", "aquí"], ng) == 0


def test_ollama_provider_records_build_and_tokens(monkeypatch):
    calls = {}

    def fake_post(path, payload, timeout=600):
        calls["payload"] = payload
        return {"response": "texto", "prompt_eval_count": 10, "eval_count": 3, "done": True}

    monkeypatch.setattr(ollama, "_post", fake_post)
    monkeypatch.setattr(ollama, "model_digest", lambda m: "abc123")
    p = get_provider("ollama")
    r = p.generate("hola", "m:1b", GenerationParams(temperature=0.2, seed=5, max_tokens=50))
    assert not p.paid and r.cost_usd == 0.0 and r.model_id == "m:1b@abc123"
    assert calls["payload"]["options"] == {"temperature": 0.2, "top_p": 1.0, "num_predict": 50, "seed": 5}
    assert (r.input_tokens, r.output_tokens) == (10, 3)


def test_corpus_role_defaults_to_primary_and_is_validated():
    base = dict(document_id="d", author_id="a", title="t", work_id="w", genre="g")
    assert DocumentRecord(**base).corpus_role == "primary"
    assert DocumentRecord(**base, corpus_role="complementary").corpus_role == "complementary"
    with pytest.raises(ValueError):
        DocumentRecord(**base, corpus_role="other")


def test_unknown_provider_has_no_silent_fallback():
    with pytest.raises(NotImplementedError):
        get_provider("openai")
    json.dumps({})  # keep json import used for parity with other tests


def test_verse_compliance():
    from plim.evaluation.generated import verse_compliance

    poem = "\n".join(["Tierra de mis amores y de sol"] * 10)
    prose = "Este es un párrafo largo de prosa que no tiene saltos de línea ni versos cortos."
    assert verse_compliance(poem) and not verse_compliance(prose)
