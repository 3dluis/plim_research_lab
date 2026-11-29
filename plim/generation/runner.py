"""Experiment runner with append-only logging, caching, resume and budget control.

Each generation is written once to ``datasets/generated/<run_id>/generations.jsonl``
with the full prompt, parameters, provider/model, timestamps, tokens, cost and a SHA-256
of the output text. Records are never rewritten; a resumed run skips keys already present.
The AI-generated label is stored with every record.
"""

from __future__ import annotations

import datetime as dt
import json
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass
from pathlib import Path

from plim import AI_GENERATED_LABEL
from plim.generation.strategies import PromptBundle
from plim.provenance.manifest import sha256_text
from plim.providers.base import GenerationParams, LLMProvider, approx_tokens


class BudgetExceeded(RuntimeError):
    pass


@dataclass
class RunConfig:
    run_id: str
    allow_paid_calls: bool = False
    budget_usd: float = 0.0
    dry_run: bool = True
    min_interval_s: float = 0.0  # spacing between calls (free tiers are rate limited)
    max_retries_429: int = 0  # retries with exponential backoff on HTTP 429
    max_concurrency: int = 1  # parallel calls (keep 1 for local models)
    max_model_failures: int = 0  # circuit breaker: exclude a model after N technical failures (0 = off)


@dataclass
class Job:
    key: str  # author|task|strategy|model|repetition
    author_id: str
    task_id: str
    model_id: str
    repetition: int
    bundle: PromptBundle
    params: GenerationParams


class ExperimentRunner:
    def __init__(self, provider: LLMProvider, cfg: RunConfig, out_root: Path):
        self.provider = provider
        self.cfg = cfg
        self.out = out_root / cfg.run_id / "generations.jsonl"
        self.out.parent.mkdir(parents=True, exist_ok=True)
        self.spent = self._already_spent()

    def _existing(self) -> dict[str, dict]:
        if not self.out.exists():
            return {}
        recs = [
            json.loads(line) for line in self.out.read_text(encoding="utf-8").splitlines() if line.strip()
        ]
        # Only successful generations count as done; failed attempts stay in the log and the job
        # is attempted again on resume (a new record with a higher attempt number).
        return {r["key"]: r for r in recs if r.get("text") and not r.get("error")}

    def _attempts(self) -> dict[str, int]:
        if not self.out.exists():
            return {}
        counts: dict[str, int] = {}
        for line in self.out.read_text(encoding="utf-8").splitlines():
            if line.strip():
                k = json.loads(line)["key"]
                counts[k] = counts.get(k, 0) + 1
        return counts

    def _already_spent(self) -> float:
        return sum(r.get("cost_usd", 0.0) for r in self._existing().values())

    def estimate(self, jobs: list[Job]) -> float:
        return sum(
            self.provider.estimate_cost(approx_tokens(j.bundle.prompt), j.params.max_tokens, j.model_id)
            for j in jobs
        )

    def write_run_manifest(self, extra: dict) -> None:
        """Append-only run manifest next to the generations (one JSON object per invocation)."""
        rec = {
            "run_id": self.cfg.run_id,
            "provider": self.provider.name,
            "invoked_at": dt.datetime.now(dt.UTC).isoformat(),
            **extra,
        }
        with (self.out.parent / "run_manifest.jsonl").open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")

    def run(self, jobs: list[Job]) -> dict[str, int | float]:
        if self.provider.paid and not self.cfg.allow_paid_calls:
            raise BudgetExceeded("paid provider requested but allow_paid_calls is false")
        # Only jobs without a successful generation will be called again.
        done_before = self._existing() if self.out.exists() else {}
        estimate = self.estimate([j for j in jobs if j.key not in done_before])
        if self.provider.paid and self.spent + estimate > self.cfg.budget_usd:
            raise BudgetExceeded(
                f"estimated {estimate:.2f} USD + spent {self.spent:.2f} > budget {self.cfg.budget_usd}"
            )
        if self.cfg.dry_run:
            return {"planned": len(jobs), "estimated_cost_usd": estimate, "executed": 0, "skipped": 0}
        done = self._existing()
        attempts = self._attempts()
        lock = threading.Lock()
        failures: dict[str, int] = {}
        excluded: set[str] = set()
        counters = {"executed": 0, "skipped": 0}
        pending = []
        for job in jobs:
            if job.key in done:
                counters["skipped"] += 1
            else:
                pending.append(job)

        def call(job: Job) -> None:
            with lock:
                if job.model_id in excluded:
                    counters["skipped"] += 1
                    return
            started = dt.datetime.now(dt.UTC).isoformat()
            retries = 0
            while True:
                if self.cfg.min_interval_s:
                    time.sleep(self.cfg.min_interval_s)
                try:
                    resp = self.provider.generate(job.bundle.prompt, job.model_id, job.params)
                    error = resp.error
                except Exception as exc:  # recorded, never hidden
                    resp, error = None, repr(exc)
                if error and "HTTP 429" in error and retries < self.cfg.max_retries_429:
                    retries += 1
                    time.sleep(min(300, 10 * 2**retries))
                    continue
                break
            with lock:
                attempts[job.key] = attempts.get(job.key, 0) + 1
                rec = {
                    "key": job.key,
                    "run_id": self.cfg.run_id,
                    "author_id": job.author_id,
                    "task_id": job.task_id,
                    "strategy": job.bundle.strategy,
                    "variant": job.bundle.variant,
                    "repetition": job.repetition,
                    "provider": self.provider.name,
                    "model_id": job.model_id,
                    # Exact build reported by the provider (e.g. local digest or dated snapshot).
                    "model_resolved": resp.model_id if resp else None,
                    "params": asdict(job.params),
                    "prompt": job.bundle.prompt,
                    "prompt_sha256": sha256_text(job.bundle.prompt),
                    "example_ids": job.bundle.example_ids,
                    "profile_version": job.bundle.profile_version,
                    "started_at": started,
                    "text": resp.text if resp else None,
                    "text_sha256": sha256_text(resp.text) if resp else None,
                    "input_tokens": resp.input_tokens if resp else None,
                    "output_tokens": resp.output_tokens if resp else None,
                    "cost_usd": resp.cost_usd if resp else 0.0,
                    "latency_s": resp.latency_s if resp else None,
                    "refusal": resp.refusal if resp else None,
                    "error": error,
                    "attempt": attempts[job.key],
                    "retries_429": retries,
                    "ai_generated_label": AI_GENERATED_LABEL,
                }
                fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
                fh.flush()
                self.spent += resp.cost_usd if resp else 0.0
                counters["executed"] += 1
                if error:
                    failures[job.model_id] = failures.get(job.model_id, 0) + 1
                    if (
                        self.cfg.max_model_failures
                        and failures[job.model_id] >= self.cfg.max_model_failures
                        and job.model_id not in excluded
                    ):
                        excluded.add(job.model_id)
                        self.write_run_manifest(
                            {
                                "event": "model_excluded_circuit_breaker",
                                "model": job.model_id,
                                "failures": failures[job.model_id],
                                "last_error": error[:300],
                            }
                        )
                if self.provider.paid and self.spent > self.cfg.budget_usd:
                    raise BudgetExceeded(f"budget exhausted after {counters['executed']} generations")

        with self.out.open("a", encoding="utf-8") as fh:
            if self.cfg.max_concurrency <= 1:
                for job in pending:
                    call(job)
            else:
                with ThreadPoolExecutor(max_workers=self.cfg.max_concurrency) as pool:
                    for fut in [pool.submit(call, j) for j in pending]:
                        fut.result()
        executed, skipped = counters["executed"], counters["skipped"]
        return {
            "planned": len(jobs),
            "estimated_cost_usd": estimate,
            "executed": executed,
            "skipped": skipped,
        }
