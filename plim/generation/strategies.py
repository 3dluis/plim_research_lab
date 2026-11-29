"""Prompt builders for the experimental conditions G0-G5.

Prompts are rendered from templates plus a common content card (``ContentCard``) so that
every model develops the same core ideas. Few-shot and RAG examples can only come from
the train split; ``build_prompt`` raises if an example is not marked as train.

G3 deliberately omits the author's name: it tests whether the measured profile alone
conditions style.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field

STRATEGIES = ("G0", "G1", "G2", "G3", "G4", "G5")


@dataclass(frozen=True)
class ContentCard:
    task_id: str
    test_type: str  # "A_historical_proximity" | "B_modern_transfer"
    topic: str
    genre: str
    required_ideas: tuple[str, ...]
    target_words: int = 400


@dataclass(frozen=True)
class StyleExample:
    document_id: str
    split: str
    text: str


@dataclass
class PromptBundle:
    strategy: str
    prompt: str
    example_ids: list[str] = field(default_factory=list)
    profile_version: str | None = None


def _content_block(card: ContentCard) -> str:
    ideas = "\n".join(f"- {i}" for i in card.required_ideas)
    return (
        f"Tema: {card.topic}\nGénero: {card.genre}\nExtensión aproximada: {card.target_words} palabras.\n"
        f"Ideas que el texto debe desarrollar, sin añadir hechos nuevos:\n{ideas}\n"
        "No atribuyas el texto ni sus opiniones a ninguna persona real. Escribe solo el texto."
    )


def build_prompt(
    strategy: str,
    card: ContentCard,
    author_name: str | None = None,
    examples: list[StyleExample] | None = None,
    profile: dict | None = None,
) -> PromptBundle:
    if strategy not in STRATEGIES:
        raise ValueError(strategy)
    examples = examples or []
    for ex in examples:
        if ex.split != "train":
            raise ValueError(f"example {ex.document_id} comes from split '{ex.split}': only train is allowed")
    content = _content_block(card)
    if strategy == "G0":
        return PromptBundle(strategy, f"Escribe un texto en español.\n\n{content}")
    if strategy == "G1":
        if not author_name:
            raise ValueError("G1 requires author_name")
        return PromptBundle(
            strategy,
            f"Escribe un texto en español imitando el estilo lingüístico de {author_name} "
            f"(forma de escribir, no sus opiniones).\n\n{content}",
        )
    ex_block = "\n\n".join(f"<ejemplo id='{e.document_id}'>\n{e.text}\n</ejemplo>" for e in examples)
    ids = [e.document_id for e in examples]
    if strategy in ("G2", "G4"):
        if not examples:
            raise ValueError(f"{strategy} requires examples")
        who = f" de {author_name}" if strategy == "G2" and author_name else ""
        return PromptBundle(
            strategy,
            f"Estos son fragmentos auténticos{who}. Úsalos solo como referencia de estilo; no copies frases.\n\n"
            f"{ex_block}\n\nEscribe un texto nuevo con ese estilo.\n\n{content}",
            ids,
        )
    if profile is None:
        raise ValueError(f"{strategy} requires a profile")
    prof = json.dumps(_profile_for_prompt(profile), ensure_ascii=False, indent=1)
    if strategy == "G3":
        return PromptBundle(
            strategy,
            f"Escribe un texto cuyo estilo se ajuste a este perfil lingüístico medido:\n{prof}\n\n{content}",
            [],
            profile.get("profile_version"),
        )
    # G5: profile + retrieved examples, no author name.
    if not examples:
        raise ValueError("G5 requires examples")
    return PromptBundle(
        strategy,
        f"Perfil lingüístico medido:\n{prof}\n\nFragmentos de referencia (no copies frases):\n{ex_block}\n\n"
        f"Escribe un texto nuevo que respete el perfil y el estilo de los fragmentos.\n\n{content}",
        ids,
        profile.get("profile_version"),
    )


def _profile_for_prompt(profile: dict) -> dict:
    """Strip identifying fields (author id, document references) from the profile."""
    hidden = {"author_id", "representative_documents", "evidence", "style_embeddings"}
    return {k: v for k, v in profile.items() if k not in hidden}
