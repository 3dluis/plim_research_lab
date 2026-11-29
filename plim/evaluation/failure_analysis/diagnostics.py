"""FailureDiagnosticEngine (v0.1): compare diagnostic variants against a reference condition.

Unit of analysis: the cell (author x task). Repetitions inside a cell are averaged first, so
the bootstrap resamples cells, not individual generations (repetitions are not independent
evidence about the condition). Outcomes per variant:
* attribution to the target author (genre-controlled evaluator, char n-grams and function words);
* genre compliance (F16 detector) and per-dimension LIFA failure rates;
* mean input tokens (context size actually sent).
Paired differences (variant - reference) per cell, with a 95% percentile bootstrap over cells.
"""

from __future__ import annotations

import json
from collections import defaultdict

import numpy as np

from plim.paths import GENERATED, RESULTS

OUT = RESULTS / "benchmark" / "diagnostics"


def _cell(key: str) -> str:
    a, task, *_ = key.split("|")
    return f"{a}|{task}"


def _boot(diffs: list[float], n: int = 4000, seed: int = 0) -> tuple[float, float, float]:
    d = np.array(diffs, dtype=float)
    if len(d) == 0:
        return float("nan"), float("nan"), float("nan")
    rng = np.random.default_rng(seed)
    boots = [float(np.mean(rng.choice(d, size=len(d), replace=True))) for _ in range(n)]
    return float(d.mean()), float(np.quantile(boots, 0.025)), float(np.quantile(boots, 0.975))


def compare_variants(run_id: str, reference: str, experiment_id: str) -> dict:
    gens = {
        json.loads(x)["key"]: json.loads(x)
        for x in (GENERATED / run_id / "generations.jsonl").read_text(encoding="utf-8").splitlines()
        if x.strip()
    }
    ev = sorted((RESULTS / "metrics").glob(f"generated_eval_{run_id}_evalv*.json"))[-1]
    e = json.loads(ev.read_text(encoding="utf-8"))
    det = {
        json.loads(x)["key"]: json.loads(x)
        for x in (RESULTS / "benchmark" / "metrics" / f"detections_{run_id}.jsonl")
        .read_text(encoding="utf-8")
        .splitlines()
    }
    # outcome[model][variant][cell] -> list of per-generation outcome dicts
    outcome: dict = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))
    for g in e["generations"]:
        k = g["key"]
        variant = gens[k].get("variant") or gens[k]["strategy"]
        d = det.get(k, {"detections": []})
        o = {
            "attr_char": int(g["predicted_genre_controlled"]["char/svm"] == g["author_id"]),
            "attr_fw": int(g["predicted_genre_controlled"]["fw/cosine_delta"] == g["author_id"]),
            "input_tokens": gens[k].get("input_tokens") or 0,
        }
        for x in d["detections"]:
            if x["severity"] != "N/A":
                o[f"fail_{x['category']}_{x['dimension']}"] = int(x["failed"])
        outcome[g["model_id"]][variant][_cell(k)].append(o)
    result: dict = {"run_id": run_id, "experiment_id": experiment_id, "reference": reference, "models": {}}
    for model, variants in outcome.items():
        ref = variants.get(reference)
        if not ref:
            continue
        mres = {}
        for variant, cells in variants.items():
            metrics = sorted({m for lst in cells.values() for o in lst for m in o})
            row: dict = {"n_generations": sum(len(v) for v in cells.values()), "n_cells": len(cells)}
            for m in metrics:
                means = {
                    c: float(np.mean([o[m] for o in lst if m in o]))
                    for c, lst in cells.items()
                    if any(m in o for o in lst)
                }
                row[m] = float(np.mean(list(means.values()))) if means else None
                if variant != reference and m in {"attr_char", "attr_fw"} | {
                    k for k in metrics if k.startswith("fail_")
                }:
                    paired = [
                        means[c] - float(np.mean([o[m] for o in ref[c] if m in o]))
                        for c in means
                        if c in ref and any(m in o for o in ref[c])
                    ]
                    mean, lo, hi = _boot(paired)
                    row[f"diff_vs_ref__{m}"] = {"mean": mean, "ci95": [lo, hi], "n_cells": len(paired)}
            mres[variant] = row
        result["models"][model] = mres
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"diagnostics_{run_id}.json").write_text(
        json.dumps(result, indent=1, ensure_ascii=False), encoding="utf-8"
    )
    return result
