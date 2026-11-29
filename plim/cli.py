"""`plim` command-line interface."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import typer
import yaml

from plim import pipeline
from plim.integrity import registry
from plim.paths import CONFIGS, DOCUMENTS_MANIFEST, GENERATED, RESULTS, ROOT
from plim.provenance.manifest import load_manifest, validate_manifest

app = typer.Typer(help="PLIM Research Lab command-line interface.", no_args_is_help=True)
research = typer.Typer(help="Literature and research registry.")
corpus = typer.Typer(help="Historical corpus management.")
features = typer.Typer(help="Linguistic feature extraction.")
profiles = typer.Typer(help="Linguistic identity profiles.")
authors = typer.Typer(help="Authorship attribution on authentic texts.")
experiment = typer.Typer(help="LLM generation experiments.")
statistics = typer.Typer(help="Statistical analysis.")
report = typer.Typer(help="Reports.")
dashboard = typer.Typer(help="Dashboard.")
integrity = typer.Typer(help="Experimental integrity registry.")
analysis = typer.Typer(help="Bias and confound experiments (phase 2b).")
benchmark = typer.Typer(help="PLIM Failure Benchmark (LIFA).")
for name, sub in [
    ("research", research),
    ("corpus", corpus),
    ("features", features),
    ("profiles", profiles),
    ("authors", authors),
    ("experiment", experiment),
    ("statistics", statistics),
    ("report", report),
    ("dashboard", dashboard),
    ("integrity", integrity),
    ("analysis", analysis),
    ("benchmark", benchmark),
]:
    app.add_typer(sub, name=name)


def _echo(obj: object) -> None:
    typer.echo(json.dumps(obj, indent=1, ensure_ascii=False, default=str))


@research.command("discover")
def research_discover() -> None:
    """Summarize the literature matrix (verification status counts)."""
    import csv

    p = ROOT / "research" / "literature_matrix.csv"
    if not p.exists():
        typer.echo("research/literature_matrix.csv not found")
        raise typer.Exit(1)
    rows = list(csv.DictReader(p.open(encoding="utf-8")))
    counts: dict[str, int] = {}
    for r in rows:
        counts[r.get("verification_status", "?")] = counts.get(r.get("verification_status", "?"), 0) + 1
    _echo({"publications": len(rows), "by_verification_status": counts})


@corpus.command("discover")
def corpus_discover(author: str = typer.Option(None, help="author_id filter")) -> None:
    """List manifest entries (catalogued sources) for an author."""
    recs = [r for r in load_manifest() if author is None or r.author_id == author]
    _echo(
        [
            {
                k: getattr(r, k)
                for k in ("document_id", "title", "copyright_status", "processing_status", "word_count")
            }
            for r in recs
        ]
    )


@corpus.command("validate")
def corpus_validate() -> None:
    problems = validate_manifest(load_manifest())
    _echo({"manifest": str(DOCUMENTS_MANIFEST.relative_to(ROOT)), "problems": problems})
    if problems:
        raise typer.Exit(1)


@corpus.command("ingest")
def corpus_ingest() -> None:
    """Build diplomatic and normalized texts for allowed documents."""
    _echo(pipeline.ingest_and_normalize())


@corpus.command("normalize")
def corpus_normalize() -> None:
    """Alias of ingest: normalization is always regenerated from the diplomatic layer."""
    _echo(pipeline.ingest_and_normalize())


@corpus.command("split")
def corpus_split(seed: int = 20261129) -> None:
    data = pipeline.run_split(seed)
    _echo({"warnings": data["warnings"], "leakage": data["leakage"], "documents": data["documents"]})
    if data["leakage"]:
        raise typer.Exit(1)


@features.command("extract")
def features_extract(chunk_size: int = 1000) -> None:
    typer.echo(str(pipeline.extract_features(chunk_size)))


@profiles.command("build")
def profiles_build(chunk_size: int = 1000) -> None:
    for p in pipeline.build_profiles(chunk_size):
        typer.echo(str(p.relative_to(ROOT)))


@authors.command("classify")
def authors_classify(
    chunk_size: int = 1000, permutations: int = 20, prose_only: bool = False, unit_level: bool = False
) -> None:
    s = pipeline.classify(chunk_size, permutations, prose_only, unit_level)
    _echo(
        {
            "n_chunks": s["n_chunks"],
            "chunks_per_author": s["chunks_per_author"],
            "results": [
                {
                    k: r[k]
                    for k in ("view", "method", "balanced_accuracy", "macro_f1", "permutation_p", "n_folds")
                }
                for r in s["results"]
            ],
        }
    )


def total_spent_usd() -> float:
    """Actual spend recorded by providers across all runs (append-only logs)."""
    total = 0.0
    for f in GENERATED.glob("*/generations.jsonl"):
        for line in f.read_text(encoding="utf-8").splitlines():
            if line.strip():
                total += float(json.loads(line).get("cost_usd") or 0.0)
    return total


@experiment.command("spent")
def experiment_spent() -> None:
    """Total spend recorded so far vs. the authorized cap (configs/budget.yaml)."""
    auth = yaml.safe_load((CONFIGS / "budget.yaml").read_text(encoding="utf-8"))["authorizations"]
    _echo(
        {
            "spent_usd": round(total_spent_usd(), 6),
            "authorized_usd": sum(a["authorized_total_usd"] for a in auth),
        }
    )


@experiment.command("run")
def experiment_run(
    config: Path = typer.Option(CONFIGS / "experiments.yaml"),
    dry_run: bool = typer.Option(True, "--dry-run/--execute"),
) -> None:
    """Plan (default) or execute generations. Only the offline mock provider is wired."""
    from plim.experiments_plan import plan_jobs
    from plim.generation.runner import ExperimentRunner, RunConfig
    from plim.providers.base import get_provider

    cfg = yaml.safe_load(config.read_text(encoding="utf-8"))
    run = cfg["run"]
    provider = get_provider(run["provider"], **run.get("provider_options", {}))
    runner = ExperimentRunner(
        provider,
        RunConfig(
            run["run_id"],
            run.get("allow_paid_calls", False),
            run.get("budget_usd", 0.0),
            dry_run,
            run.get("min_interval_s", 0.0),
            run.get("max_retries_429", 0),
            run.get("max_concurrency", 1),
            run.get("max_model_failures", 0),
        ),
        GENERATED,
    )
    jobs = plan_jobs(cfg)
    if provider.paid:
        auth = yaml.safe_load((CONFIGS / "budget.yaml").read_text(encoding="utf-8"))["authorizations"]
        cap = sum(a["authorized_total_usd"] for a in auth if a["provider"] == run["provider"])
        spent = total_spent_usd()
        done = runner._existing()
        estimate = runner.estimate([j for j in jobs if j.key not in done])
        if spent + estimate > cap:
            typer.echo(f"refused: spent {spent:.4f} + estimate {estimate:.4f} > authorized {cap:.2f} USD")
            raise typer.Exit(2)
    if not dry_run:
        import hashlib

        extra: dict = {
            "config_path": str(config),
            "config_sha256": hashlib.sha256(config.read_bytes()).hexdigest(),
            "models": run["models"],
            "n_jobs": len(jobs),
        }
        if run["provider"] == "openrouter":
            extra["provider_options"] = run.get("provider_options", {})
            from plim.providers.openrouter import catalogue

            extra["catalogue_prices_usd_per_token"] = {
                m: catalogue()[m]["pricing"] for m in run["models"] if m in catalogue()
            }
        if run["provider"] == "ollama":
            from plim.providers.ollama import model_digest

            extra["model_digests"] = {m: model_digest(m) for m in run["models"]}
        runner.write_run_manifest(extra)
    _echo(runner.run(jobs))


@experiment.command("budget")
def experiment_budget(
    config: Path = typer.Option(CONFIGS / "experiments.yaml"),
    expected_output_tokens: int = typer.Option(506, help="mean output tokens measured in the local pilot"),
) -> None:
    """Cost per model before any call: upper bound (max_tokens) and expected (measured output)."""
    from plim.experiments_plan import plan_jobs
    from plim.providers.base import approx_tokens, get_provider

    cfg = yaml.safe_load(config.read_text(encoding="utf-8"))
    run = cfg["run"]
    provider = get_provider(run["provider"], **run.get("provider_options", {}))
    jobs = plan_jobs(cfg)
    rows = {}
    for m in run["models"]:
        mj = [j for j in jobs if j.model_id == m]
        tin = sum(approx_tokens(j.bundle.prompt) for j in mj)
        rows[m] = {
            "generations": len(mj),
            "input_tokens_est": tin,
            "upper_bound_usd": round(provider.estimate_cost(tin, sum(j.params.max_tokens for j in mj), m), 4),
            "expected_usd": round(provider.estimate_cost(tin, expected_output_tokens * len(mj), m), 4),
        }
    total_ub = round(sum(r["upper_bound_usd"] for r in rows.values()), 4)
    total_ex = round(sum(r["expected_usd"] for r in rows.values()), 4)
    _echo(
        {
            "config": str(config),
            "per_model": rows,
            "total_upper_bound_usd": total_ub,
            "total_expected_usd": total_ex,
            "note": "input tokens use the chars/4 approximation; Spanish usually tokenizes ~20-30% higher",
        }
    )


@experiment.command("evaluate")
def experiment_evaluate(run_id: str = typer.Option(..., help="run_id under datasets/generated/")) -> None:
    """Evaluate a generation run with evaluator models fitted on human texts only."""
    from plim.evaluation.generated import evaluate_run

    res = evaluate_run(run_id)
    _echo(
        {
            "n": res["n_generations_evaluated"],
            "human_between": res["human_mean_between_author_distance"],
            "by_strategy": res["by_strategy"],
        }
    )


@statistics.command("analyze")
def statistics_analyze() -> None:
    p = RESULTS / "metrics" / "attribution_lounit_c1000.json"
    if not p.exists():
        typer.echo("run `plim authors classify` first")
        raise typer.Exit(1)
    s = json.loads(p.read_text(encoding="utf-8"))
    _echo([{k: r[k] for k in ("view", "method", "balanced_accuracy", "permutation_p")} for r in s["results"]])


@statistics.command("distances")
def statistics_distances(chunk_size: int = 1000) -> None:
    """Cosine Delta between unit centroids: within-author vs between-author."""
    s = pipeline.unit_distances(chunk_size)
    _echo({k: s[k] for k in ("n_units", "within_author_mean", "between_authors_mean", "between_authors_min")})


@report.command("generate")
def report_generate() -> None:
    from plim.reporting import write_phase2_report

    typer.echo(str(write_phase2_report()))


@dashboard.command("start")
def dashboard_start() -> None:
    subprocess.run(
        [sys.executable, "-m", "streamlit", "run", str(ROOT / "dashboard" / "app.py")], check=False
    )


@analysis.command("bias")
def analysis_bias(unit_permutations: int = 999) -> None:
    """Orthography, text layer, topic, editorial mediation and structure-aware permutations."""
    from plim.analysis import run_all

    res = run_all(unit_permutations)
    _echo({k: (v.get("experiment") if isinstance(v, dict) else len(v)) for k, v in res.items()})


@analysis.command("genre")
def analysis_genre() -> None:
    """EXP-GENRE-01: within-genre attribution against control authors, book-level permutation."""
    from plim.analysis import genre_controlled

    res = genre_controlled()
    _echo({g: {k: v["balanced_accuracy"] for k, v in i["configs"].items()} for g, i in res["groups"].items()})


@benchmark.command("validate")
def benchmark_validate() -> None:
    from plim.benchmark import validate

    problems = validate()
    _echo({"problems": problems})
    if problems:
        raise typer.Exit(1)


@benchmark.command("list-tasks")
def benchmark_list_tasks() -> None:
    from plim.benchmark import list_tasks

    for t in list_tasks():
        typer.echo(f"{t['id']}  {t['status']:<12} {t['name']}")


@benchmark.command("list-models")
def benchmark_list_models() -> None:
    """Models referenced by run configs, with today's OpenRouter catalogue price when applicable."""
    from plim.providers.openrouter import catalogue

    cat = catalogue()
    seen: dict[str, dict] = {}
    for path in list(CONFIGS.glob("experiments*.yaml")) + list((ROOT / "experiments").rglob("*.yaml")):
        run = (yaml.safe_load(path.read_text(encoding="utf-8")) or {}).get("run", {})
        for m in run.get("models", []):
            seen.setdefault(m, {"provider": run.get("provider"), "configs": []})["configs"].append(path.name)
    for m, info in sorted(seen.items()):
        price = cat.get(m, {}).get("pricing", {}) if info["provider"] == "openrouter" else {}
        ctx = cat.get(m, {}).get("context_length") if info["provider"] == "openrouter" else None
        typer.echo(
            f"{m:45} {info['provider']:10} ctx={ctx} price={price.get('prompt')}/{price.get('completion')} {','.join(info['configs'])}"
        )


@benchmark.command("failures")
def benchmark_failures(run_id: str, experiment_id: str, register: bool = True) -> None:
    """Apply calibrated LIFA detectors to a run and append observed failure patterns to the registry."""
    from plim.evaluation.failure_analysis.engine import analyze_run

    res = analyze_run(run_id, experiment_id, register=register)
    _echo({"n": res["n_generations"], "registered": len(res.get("registered_ids", []))})


@benchmark.command("scorecard")
def benchmark_scorecard(runs: str = typer.Option(..., help="comma-separated run ids")) -> None:
    from plim.benchmark import leaderboard, scorecards

    cards = scorecards([r.strip() for r in runs.split(",") if r.strip()])
    leaderboard(cards)
    _echo(
        {
            m: {k: c[k] for k in ("generations_ok", "technical_errors", "refusals", "cost_usd")}
            for m, c in cards.items()
        }
    )


@integrity.command("snapshot")
def integrity_snapshot() -> None:
    _echo({"files": len(registry.snapshot())})


@integrity.command("verify")
def integrity_verify() -> None:
    res = registry.verify()
    _echo(res)
    if res["modified"] or res["missing"]:
        raise typer.Exit(1)


if __name__ == "__main__":
    app()
