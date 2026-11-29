"""Experiment runner with append-only logging, caching, resume and budget control.

Each generation is written once to ``datasets/generated/<run_id>/generations.jsonl``
with the full prompt, parameters, provider/model, timestamps, tokens, cost and a SHA-256
of the output text. Records are never rewritten; a resumed run skips keys already present.
The AI-generated label is stored with every record.
"""

from __future__ import annotations

import datetime as dt
import json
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
        return {r["key"]: r for r in recs}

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
        estimate = self.estimate(jobs)
        if self.provider.paid and self.spent + estimate > self.cfg.budget_usd:
            raise BudgetExceeded(
                f"estimated {estimate:.2f} USD + spent {self.spent:.2f} > budget {self.cfg.budget_usd}"
            )
        if self.cfg.dry_run:
            return {"planned": len(jobs), "estimated_cost_usd": estimate, "executed": 0, "skipped": 0}
        done = self._existing()
        executed = skipped = 0
        with self.out.open("a", encoding="utf-8") as fh:
            for job in jobs:
                if job.key in done:
                    skipped += 1
                    continue
                started = dt.datetime.now(dt.UTC).isoformat()
                try:
                    resp = self.provider.generate(job.bundle.prompt, job.model_id, job.params)
                    error = resp.error
                except Exception as exc:  # recorded, never hidden
                    resp, error = None, repr(exc)
                rec = {
                    "key": job.key,
                    "run_id": self.cfg.run_id,
                    "author_id": job.author_id,
                    "task_id": job.task_id,
                    "strategy": job.bundle.strategy,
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
                    "ai_generated_label": AI_GENERATED_LABEL,
                }
                fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
                fh.flush()
                self.spent += resp.cost_usd if resp else 0.0
                executed += 1
                if self.provider.paid and self.spent > self.cfg.budget_usd:
                    raise BudgetExceeded(f"budget exhausted after {executed} generations")
        return {
            "planned": len(jobs),
            "estimated_cost_usd": estimate,
            "executed": executed,
            "skipped": skipped,
        }
