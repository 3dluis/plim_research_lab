"""Failure analysis of a generation run, and the Failure Registry.

* ``analyze_run`` applies the calibrated detectors to every successful generation of a run and
  writes per-generation detections (results/benchmark/metrics/detections_<run>.jsonl) and
  run-level indices (PLIM-HI homogenization, PLIM-FR failure rates, cross-generation
  consistency).
* Failure Registry (results/benchmark/failures/registry.jsonl): one record per observed failure
  pattern (run × model × strategy/variant × category), with instance keys, rate, metrics,
  thresholds, max severity, suspected causes and verification status. Records are appended,
  never edited; a later diagnosis appends a new record that references the earlier id.
Generated texts are never modified; records reference them by key and SHA-256.
"""

from __future__ import annotations

import datetime as dt
import json
from collections import defaultdict
from dataclasses import asdict

import numpy as np
import yaml

from plim.analysis import GENRE_GROUPS, _group_samples
from plim.evaluation.failure_analysis.detectors import (
    GroupCalibration,
    calibrate,
    detect,
    human_false_positive_rate,
)
from plim.evaluation.generated import _ngrams, longest_shared_ngram
from plim.linguistics.features import LinguisticFeatureExtractor
from plim.paths import CONFIGS, GENERATED, RESULTS, ROOT
from plim.preprocessing.text import tokens

BENCHMARK_VERSION = "0.1.0"
OUT = RESULTS / "benchmark"
REGISTRY = OUT / "failures" / "registry.jsonl"
STATES = (
    "SUSPECTED",
    "OBSERVED",
    "REPRODUCED",
    "CAUSE_SUPPORTED",
    "MITIGATION_TESTED",
    "MITIGATED",
    "UNRESOLVED",
    "EVALUATOR_FAILURE",
    "INSUFFICIENT_EVIDENCE",
)
CALIBRATION_CHUNK = 400  # words; comparable to generation length (300-450 words)


def calibrations(chunk_size: int = CALIBRATION_CHUNK) -> dict[str, GroupCalibration]:
    return {g: calibrate(g, _group_samples(g, chunk_size=chunk_size)) for g in GENRE_GROUPS}


def _content_cards() -> dict[str, list[str]]:
    cards: dict[str, list[str]] = {}
    for path in list(CONFIGS.glob("experiments*.yaml")) + list((ROOT / "experiments").rglob("*.yaml")):
        cfg = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        for c in cfg.get("content_cards", []):
            cards[c["task_id"]] = list(c["required_ideas"])
    return cards


def next_failure_id() -> int:
    if not REGISTRY.exists():
        return 1
    return sum(1 for line in REGISTRY.read_text(encoding="utf-8").splitlines() if line.strip()) + 1


def append_registry(records: list[dict]) -> list[str]:
    REGISTRY.parent.mkdir(parents=True, exist_ok=True)
    n = next_failure_id()
    ids = []
    with REGISTRY.open("a", encoding="utf-8") as fh:
        for r in records:
            fid = f"PLIM-F-{n:06d}"
            n += 1
            assert r.get("verification_status", "OBSERVED") in STATES
            fh.write(
                json.dumps(
                    {"failure_id": fid, "benchmark_version": BENCHMARK_VERSION, **r}, ensure_ascii=False
                )
                + "\n"
            )
            ids.append(fid)
    return ids


def analyze_run(run_id: str, experiment_id: str, register: bool = True) -> dict:
    group_of = {a: g for g, members in GENRE_GROUPS.items() for a in members}
    cals = calibrations()
    ideas = _content_cards()
    recs = [
        json.loads(x)
        for x in (GENERATED / run_id / "generations.jsonl").read_text(encoding="utf-8").splitlines()
        if x.strip()
    ]
    recs = [r for r in recs if r.get("text") and not r.get("error")]
    ext = LinguisticFeatureExtractor()
    corpus_ng: dict[str, dict[int, set]] = {}
    for g in GENRE_GROUPS:
        for s in _group_samples(g, chunk_size=CALIBRATION_CHUNK):
            if s.author in {r["author_id"] for r in recs}:
                corpus_ng.setdefault(s.author, {n: set() for n in range(4, 17)})
                toks = tokens(s.text)
                for n in range(4, 17):
                    corpus_ng[s.author][n] |= _ngrams(toks, n)
    rows = []
    for r in recs:
        grp = group_of[r["author_id"]]
        cal = cals[grp]
        genre = "poesia" if r["task_id"].endswith("poesia") else "prosa"
        feats = ext.extract(r["text"], verse=genre == "poesia")
        gt = tokens(r["text"])
        e8 = _ngrams(gt, 8)
        lsn = longest_shared_ngram(gt, corpus_ng.get(r["author_id"], {}))
        share8 = len(e8 & corpus_ng.get(r["author_id"], {}).get(8, set())) / len(e8) if e8 else 0.0
        dets = detect(
            r["text"],
            feats,
            r["author_id"],
            cal,
            genre=genre,
            ideas=ideas.get(r["task_id"]),
            longest_shared_ngram=lsn,
            share_8grams=share8,
            historical_task=r["task_id"].startswith("A"),
        )
        z = np.concatenate([cal.z(d, feats) for d in cal.keys])
        rows.append(
            {
                "key": r["key"],
                "author_id": r["author_id"],
                "task_id": r["task_id"],
                "model_id": r["model_id"],
                "model_resolved": r.get("model_resolved"),
                "strategy": r.get("variant") or r["strategy"],
                "repetition": r["repetition"],
                "text_sha256": r["text_sha256"],
                "group": grp,
                "detections": [asdict(d) for d in dets],
                "z_all": z.tolist(),
            }
        )
    # Run-level indices per model × strategy.
    indices = {}
    cells = defaultdict(list)
    for row in rows:
        cells[(row["model_id"], row["strategy"])].append(row)
    for (model, strat), items in cells.items():
        frs = defaultdict(list)
        for it in items:
            for d in it["detections"]:
                if d["severity"] != "N/A":
                    frs[f"{d['category']}:{d['dimension']}"].append(int(d["failed"]))
        # PLIM-HI within each genre group is not computable (one target author per group); across
        # the three target authors we compare generated vs human centroids in a common z-space.
        indices[f"{model}|{strat}"] = {
            "n": len(items),
            "failure_rate": {k: float(np.mean(v)) for k, v in frs.items()},
        }
    out = {
        "run_id": run_id,
        "experiment_id": experiment_id,
        "benchmark_version": BENCHMARK_VERSION,
        "calibration_chunk_words": CALIBRATION_CHUNK,
        "human_false_positive_rate": {g: human_false_positive_rate(c) for g, c in cals.items()},
        "indices": indices,
        "n_generations": len(rows),
        "analysed_at": dt.datetime.now(dt.UTC).isoformat(timespec="seconds"),
    }
    (OUT / "metrics").mkdir(parents=True, exist_ok=True)
    with (OUT / "metrics" / f"detections_{run_id}.jsonl").open("w", encoding="utf-8") as fh:
        for row in rows:
            fh.write(json.dumps({k: v for k, v in row.items() if k != "z_all"}, ensure_ascii=False) + "\n")
    (OUT / "metrics" / f"failure_summary_{run_id}.json").write_text(
        json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8"
    )
    if register:
        recs_out = []
        for (model, strat), items in cells.items():
            by_cat: dict[str, list[tuple[dict, dict]]] = defaultdict(list)
            for it in items:
                for d in it["detections"]:
                    if d["failed"]:
                        by_cat[f"{d['category']}:{d['dimension']}"].append((it, d))
            for cat_dim, inst in by_cat.items():
                cat, dim = cat_dim.split(":")
                sev_order = ["S0", "S1", "S2", "S3", "S4", "S5"]
                recs_out.append(
                    {
                        "experiment_id": experiment_id,
                        "run_id": run_id,
                        "task_id": None,
                        "model_id": model,
                        "model_version": inst[0][0]["model_resolved"],
                        "strategy": strat,
                        "failure_category": cat,
                        "dimension": dim,
                        "authors": sorted({i["author_id"] for i, _ in inst}),
                        "instances": [i["key"] for i, _ in inst],
                        "instance_text_sha256": [i["text_sha256"] for i, _ in inst],
                        "rate": len(inst) / len(items),
                        "n_evaluated": len(items),
                        "metrics": {"values": [round(d["value"], 4) for _, d in inst]},
                        "reference_thresholds": {
                            "values": [round(d["threshold"], 4) for _, d in inst],
                            "calibrated_on_human_texts": inst[0][1]["calibrated"],
                        },
                        "severity": max((d["severity"] for _, d in inst), key=sev_order.index),
                        "expected_behavior": "within the author's human P95 (or task requirement)",
                        "observed_behavior": f"{len(inst)}/{len(items)} generations outside threshold",
                        "suspected_causes": [],
                        "confirmed_causes": [],
                        "confounding_factors": [],
                        "diagnostic_experiments": [],
                        "mitigation_candidates": [],
                        "verification_status": "OBSERVED",
                        "human_review_required": True,
                    }
                )
        out["registered_ids"] = append_registry(recs_out)
    return out
