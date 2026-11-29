import json

import pytest

from plim import AI_GENERATED_LABEL
from plim.generation.runner import BudgetExceeded, ExperimentRunner, Job, RunConfig
from plim.generation.strategies import ContentCard, StyleExample, build_prompt
from plim.integrity import registry
from plim.providers.base import GenerationParams, MockProvider
from plim.retrieval.style_rag import IndexedChunk, StyleRAGIndex

CARD = ContentCard("A01", "A_historical_proximity", "La educación", "ensayo", ("idea uno", "idea dos"))


def test_strategies_and_test_leakage_guard():
    assert "Penson" not in build_prompt("G0", CARD).prompt
    assert "Penson" in build_prompt("G1", CARD, author_name="Penson").prompt
    g3 = build_prompt(
        "G3",
        CARD,
        author_name="Penson",
        profile={"author_id": "x", "profile_version": "0.1.0", "lexical_features": {}},
    )
    assert "Penson" not in g3.prompt and "author_id" not in g3.prompt
    with pytest.raises(ValueError):
        build_prompt("G2", CARD, examples=[StyleExample("d9", "test", "texto")])


def test_runner_dry_run_resume_and_label(tmp_path):
    jobs = [
        Job(
            f"k{i}",
            "a",
            "A01",
            "mock-deterministic-v1",
            i,
            build_prompt("G0", CARD),
            GenerationParams(seed=1),
        )
        for i in range(3)
    ]
    r = ExperimentRunner(MockProvider(), RunConfig("t", dry_run=True), tmp_path)
    assert r.run(jobs)["executed"] == 0
    r = ExperimentRunner(MockProvider(), RunConfig("t", dry_run=False), tmp_path)
    assert r.run(jobs)["executed"] == 3
    assert ExperimentRunner(MockProvider(), RunConfig("t", dry_run=False), tmp_path).run(jobs)["skipped"] == 3
    rec = json.loads((tmp_path / "t" / "generations.jsonl").read_text().splitlines()[0])
    assert rec["ai_generated_label"] == AI_GENERATED_LABEL and rec["prompt"] and rec["text_sha256"]


def test_paid_provider_blocked_without_authorization(tmp_path):
    class Paid(MockProvider):
        name, paid = "paid", True

    with pytest.raises(BudgetExceeded):
        ExperimentRunner(Paid(), RunConfig("p", dry_run=False), tmp_path).run([])


def test_style_rag_refuses_test_split_and_retrieves():
    f = {"a": 1.0, "b": 2.0}
    with pytest.raises(ValueError):
        StyleRAGIndex([IndexedChunk("c1", "x", "ensayo", "test", "texto", f)])
    idx = StyleRAGIndex(
        [
            IndexedChunk("c1", "x", "ensayo", "train", "la escuela y la educación", {"a": 1.0, "b": 2.0}),
            IndexedChunk("c2", "x", "ensayo", "train", "el mar y los barcos", {"a": 5.0, "b": 0.0}),
            IndexedChunk("c3", "y", "ensayo", "train", "otra cosa", {"a": 1.0, "b": 1.0}),
        ]
    )
    assert idx.search(k=1, mode="semantic", author_id="x", query_text="educación")[0].chunk_id == "c1"
    assert len(idx.search(k=2, mode="random", author_id="x")) == 2


def test_integrity_registry_detects_modification(tmp_path):
    f = tmp_path / "datasets" / "generated" / "run" / "g.jsonl"
    f.parent.mkdir(parents=True)
    f.write_text("original")
    reg = tmp_path / "reg.json"
    registry.snapshot(tmp_path, reg)
    assert registry.verify(tmp_path, reg)["modified"] == []
    f.write_text("edited")
    assert registry.verify(tmp_path, reg)["modified"] == ["datasets/generated/run/g.jsonl"]
    assert registry.is_protected(f, tmp_path)


def test_failed_generations_are_kept_and_retried_on_resume(tmp_path):
    from plim.providers.base import GenerationResponse

    class Flaky(MockProvider):
        calls = 0

        def generate(self, prompt, model_id, params):
            Flaky.calls += 1
            if Flaky.calls == 1:
                return GenerationResponse("mock", model_id, "", 0, 0, 0.0, 0.0, error="HTTP 429: rate limit")
            return super().generate(prompt, model_id, params)

    jobs = [Job("k0", "a", "A01", "m", 0, build_prompt("G0", CARD), GenerationParams(seed=1))]
    r1 = ExperimentRunner(Flaky(), RunConfig("t", dry_run=False), tmp_path).run(jobs)
    r2 = ExperimentRunner(Flaky(), RunConfig("t", dry_run=False), tmp_path).run(jobs)
    lines = [json.loads(x) for x in (tmp_path / "t" / "generations.jsonl").read_text().splitlines()]
    assert r1["executed"] == 1 and r2["executed"] == 1
    assert [x["attempt"] for x in lines] == [1, 2] and lines[0]["error"] and not lines[1]["error"]
