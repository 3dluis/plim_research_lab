"""PLIM Failure Benchmark: thin orchestration over existing PLIM components.

Reuses the experiment runner, providers, genre-controlled evaluator (plim.evaluation.generated)
and the LIFA detectors (plim.evaluation.failure_analysis). Adds: config validation, task and
model listings, per-model scorecards and a multidimensional leaderboard (no single score).
"""

from __future__ import annotations

import json
import re
from collections import defaultdict

import numpy as np
import yaml

from plim.paths import RESULTS, ROOT

BENCH = ROOT / "benchmark"
OUT = RESULTS / "benchmark"
REGISTRY = OUT / "failures" / "registry.jsonl"
STATES = {
    "SUSPECTED",
    "OBSERVED",
    "REPRODUCED",
    "CAUSE_SUPPORTED",
    "MITIGATION_TESTED",
    "MITIGATED",
    "UNRESOLVED",
    "EVALUATOR_FAILURE",
    "INSUFFICIENT_EVIDENCE",
}


def validate() -> list[str]:
    problems: list[str] = []
    tasks = yaml.safe_load((BENCH / "configs" / "tasks.yaml").read_text(encoding="utf-8"))
    ids = [t["id"] for t in tasks["tasks"]]
    if ids != [f"TASK-{i:02d}" for i in range(1, 16)]:
        problems.append("tasks.yaml must list TASK-01..TASK-15 in order")
    tax = yaml.safe_load((BENCH / "configs" / "failure_taxonomy.yaml").read_text(encoding="utf-8"))
    codes = [c["code"] for c in tax["categories"]]
    if codes != [f"F{i:02d}" for i in range(1, 22)]:
        problems.append("failure_taxonomy.yaml must define F01..F21 in order")
    schema = json.loads((BENCH / "schemas" / "failure_record.schema.json").read_text(encoding="utf-8"))
    if REGISTRY.exists():
        seen = set()
        for n, line in enumerate(REGISTRY.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            r = json.loads(line)
            for k in schema["required"]:
                if k not in r:
                    problems.append(f"registry line {n}: missing {k}")
            if not re.fullmatch(r"PLIM-F-\d{6}", r.get("failure_id", "")):
                problems.append(f"registry line {n}: bad failure_id")
            if r.get("failure_id") in seen:
                problems.append(f"registry line {n}: duplicate failure_id")
            seen.add(r.get("failure_id"))
            if r.get("failure_category") not in codes:
                problems.append(f"registry line {n}: unknown category {r.get('failure_category')}")
            if r.get("verification_status") not in STATES:
                problems.append(f"registry line {n}: unknown status")
    return problems


def _wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return float("nan"), float("nan")
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return float(c - h), float(c + h)


def scorecards(run_ids: list[str]) -> dict[str, dict]:
    """One scorecard per model across the given runs: attribution (genre-controlled), failure
    rates per dimension with Wilson 95% CIs, technical errors, tokens, cost and latency.
    Dimensions that were not measured are reported as N/A, never as 0."""
    cards: dict[str, dict] = defaultdict(
        lambda: {"runs": [], "strategies": defaultdict(lambda: defaultdict(list))}
    )
    raw: dict[str, list[dict]] = defaultdict(list)
    for run_id in run_ids:
        gen = ROOT / "datasets" / "generated" / run_id / "generations.jsonl"
        recs = [json.loads(x) for x in gen.read_text(encoding="utf-8").splitlines() if x.strip()]
        for r in recs:
            raw[r["model_id"]].append(r)
        det = OUT / "metrics" / f"detections_{run_id}.jsonl"
        if det.exists():
            for line in det.read_text(encoding="utf-8").splitlines():
                d = json.loads(line)
                for x in d["detections"]:
                    if x["severity"] != "N/A":
                        cards[d["model_id"]]["strategies"][d["strategy"]][
                            f"{x['category']}:{x['dimension']}"
                        ].append(int(x["failed"]))
        ev = sorted((RESULTS / "metrics").glob(f"generated_eval_{run_id}_evalv*.json"))
        if ev:
            e = json.loads(ev[-1].read_text(encoding="utf-8"))
            for g in e["generations"]:
                hit = int(g["predicted_genre_controlled"]["char/svm"] == g["author_id"])
                cards[g["model_id"]]["strategies"][g["strategy"]]["attribution_char_svm"].append(hit)
        for m in raw:
            if run_id not in cards[m]["runs"]:
                cards[m]["runs"].append(run_id)
    out = {}
    for model, c in cards.items():
        rs = raw.get(model, [])
        final = {}
        for r in rs:  # last attempt per key
            final[r["key"]] = r
        ok = [r for r in final.values() if r.get("text") and not r.get("error")]
        strategies: dict[str, dict] = {}
        for st, metrics in c["strategies"].items():
            strategies[st] = {}
            for k, v in metrics.items():
                lo, hi = _wilson(sum(v), len(v))
                strategies[st][k] = {"rate": float(np.mean(v)), "n": len(v), "ci95": [lo, hi]}
        out[model] = {
            "model_id": model,
            "model_resolved": sorted({(r.get("model_resolved") or "").split("|id=")[0] for r in ok})[:5],
            "runs": c["runs"],
            "generations_planned": len(final),
            "generations_ok": len(ok),
            "technical_errors": sum(1 for r in final.values() if r.get("error") and not r.get("refusal")),
            "refusals": sum(1 for r in final.values() if r.get("refusal")),
            "input_tokens": int(sum(r.get("input_tokens") or 0 for r in ok)),
            "output_tokens": int(sum(r.get("output_tokens") or 0 for r in ok)),
            "cost_usd": round(sum(float(r.get("cost_usd") or 0) for r in rs), 6),
            "median_latency_s": float(np.median([r["latency_s"] for r in ok])) if ok else None,
            "strategies": strategies,
            "not_measured": ["F05 pragmatic", "F06 cultural", "F10 stereotyping", "human evaluation"],
        }
    (OUT / "scorecards").mkdir(parents=True, exist_ok=True)
    for model, card in out.items():
        safe = model.replace("/", "__").replace(":", "_")
        (OUT / "scorecards" / f"{safe}.json").write_text(
            json.dumps(card, indent=1, ensure_ascii=False), encoding="utf-8"
        )
    return out


def leaderboard(cards: dict[str, dict]) -> list[dict]:
    """Multidimensional table (one row per model x strategy). No overall rank is computed."""
    rows = []
    for model, c in cards.items():
        for st, m in c["strategies"].items():
            row = {
                "model": model,
                "strategy": st,
                "cost_usd_model_total": c["cost_usd"],
                "ok": c["generations_ok"],
            }
            for k, v in m.items():
                row[k] = v["rate"]
                row[f"{k}__n"] = v["n"]
            rows.append(row)
    (OUT / "leaderboard").mkdir(parents=True, exist_ok=True)
    (OUT / "leaderboard" / "leaderboard.json").write_text(
        json.dumps(rows, indent=1, ensure_ascii=False), encoding="utf-8"
    )
    return rows


def list_tasks() -> list[dict]:
    return yaml.safe_load((BENCH / "configs" / "tasks.yaml").read_text(encoding="utf-8"))["tasks"]


def registry_records() -> list[dict]:
    if not REGISTRY.exists():
        return []
    return [json.loads(x) for x in REGISTRY.read_text(encoding="utf-8").splitlines() if x.strip()]
