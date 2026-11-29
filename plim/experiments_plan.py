"""Expand configs/experiments.yaml into generation jobs."""

from __future__ import annotations

import json

from plim.generation.runner import Job
from plim.generation.strategies import ContentCard, StyleExample, build_prompt
from plim.paths import ROOT
from plim.providers.base import GenerationParams


def plan_jobs(cfg: dict) -> list[Job]:
    run = cfg["run"]
    params = GenerationParams(**run.get("params", {}))
    cards = [ContentCard(**{**c, "required_ideas": tuple(c["required_ideas"])}) for c in cfg["content_cards"]]
    jobs: list[Job] = []
    for author in cfg["authors"]:
        aid, name = author["author_id"], author["display_name"]
        prof_path = ROOT / "profiles" / "historical_authors" / f"{aid}.profile.json"
        profile = json.loads(prof_path.read_text(encoding="utf-8")) if prof_path.exists() else None
        examples = [StyleExample(f"{aid}_placeholder", "train", "[ejemplo de entrenamiento]")]
        for card in cards:
            if card.genre not in author.get("genres", [card.genre]):
                continue
            for strategy in cfg["strategies"]:
                if strategy in ("G3", "G5") and profile is None:
                    continue
                bundle = build_prompt(strategy, card, author_name=name, examples=examples, profile=profile)
                for model in run["models"]:
                    for rep in range(run.get("repetitions", 1)):
                        key = f"{aid}|{card.task_id}|{strategy}|{model}|{rep}"
                        jobs.append(Job(key, aid, card.task_id, model, rep, bundle, params))
    return jobs
