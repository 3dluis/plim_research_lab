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
    variant: str = ""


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
    options: dict | None = None,
) -> PromptBundle:
    """``options`` (diagnostic variants, LIFA): profile_format = json | compact | natural;
    compact_keys = features kept by the compact profile; profile_position = before | after
    (relative to the examples, G5 only); genre_reminder = repeat the genre at the end."""
    options = options or {}
    if strategy not in STRATEGIES:
        raise ValueError(strategy)
    examples = examples or []
    for ex in examples:
        if ex.split != "train":
            raise ValueError(f"example {ex.document_id} comes from split '{ex.split}': only train is allowed")
    content = _content_block(card)
    if options.get("genre_reminder"):
        content += f"\nRecuerda: el texto debe ser {GENRE_PHRASE.get(card.genre, card.genre)}."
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
    prof = render_profile(profile, options.get("profile_format", "json"), options.get("compact_keys"))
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
    prof_block = f"Perfil lingüístico medido:\n{prof}"
    ex_part = f"Fragmentos de referencia (no copies frases):\n{ex_block}"
    first, second = (
        (ex_part, prof_block) if options.get("profile_position") == "after" else (prof_block, ex_part)
    )
    return PromptBundle(
        strategy,
        f"{first}\n\n{second}\n\n"
        f"Escribe un texto nuevo que respete el perfil y el estilo de los fragmentos.\n\n{content}",
        ids,
        profile.get("profile_version"),
    )


def _profile_for_prompt(profile: dict) -> dict:
    """Strip identifying fields (author id, document references) from the profile."""
    hidden = {"author_id", "representative_documents", "evidence", "style_embeddings"}
    return {k: v for k, v in profile.items() if k not in hidden}


GENRE_PHRASE = {
    "poesia": "un poema en verso, con líneas cortas",
    "ensayo": "un ensayo en prosa",
    "narrativa": "una narración en prosa",
}

FEATURE_LABELS = {
    "sent_len_mean": "longitud media de la oración (palabras)",
    "sent_len_cv": "variación relativa de la longitud de las oraciones",
    "para_len_mean": "longitud media del párrafo (palabras)",
    "mattr": "riqueza léxica (MATTR)",
    "word_len_mean": "longitud media de la palabra (letras)",
    "function_word_ratio": "proporción de palabras funcionales",
    "commas_per_sent": "comas por oración",
    "punct_semicolon_per_k": "punto y coma por 1.000 palabras",
    "punct_colon_per_k": "dos puntos por 1.000 palabras",
    "punct_exclamation_close_per_k": "exclamaciones por 1.000 palabras",
    "punct_question_close_per_k": "interrogaciones por 1.000 palabras",
    "subordinators_per_sent": "subordinantes por oración",
    "verse_words_mean": "palabras por verso",
    "verse_syll_mean": "sílabas ortográficas por verso",
    "rhyme_assonant_rate": "proporción de versos con rima asonante",
    "enjambment_proxy": "proporción de versos sin puntuación final",
}


def _flat_means(profile: dict) -> dict[str, float]:
    out = {}
    for group, feats in profile.items():
        if group.endswith("_features") and isinstance(feats, dict):
            for k, v in feats.items():
                if isinstance(v, dict) and "mean" in v:
                    out[k] = v["mean"]
    return out


def render_profile(profile: dict, fmt: str = "json", compact_keys: list[str] | None = None) -> str:
    """Render the measured profile for a prompt: full JSON (default), compact JSON with selected
    features only, or the same selected features written as natural-language statements."""
    if fmt == "json":
        return json.dumps(_profile_for_prompt(profile), ensure_ascii=False, indent=1)
    means = _flat_means(profile)
    keys = [k for k in (compact_keys or sorted(means)) if k in means]
    if fmt == "compact":
        return json.dumps({k: round(means[k], 3) for k in keys}, ensure_ascii=False, indent=1)
    if fmt == "natural":
        lines = [
            f"- {FEATURE_LABELS.get(k, k.replace('_', ' '))}: alrededor de {means[k]:.2f}".replace(".", ",")
            for k in keys
        ]
        return "\n".join(lines)
    raise ValueError(fmt)


def build_composite_prompt(
    card: ContentCard,
    *,
    author_name: str | None = None,
    profile: dict | None = None,
    profile_format: str = "json",
    compact_keys: list[str] | None = None,
    examples: list[StyleExample] | None = None,
    label: str = "CX",
) -> PromptBundle:
    """Diagnostic condition built from independent components (LIFA ablations and
    counterfactuals). It never redefines G0-G5: the bundle strategy is ``label`` (e.g. "ABL" or
    "CF") and the variant name identifies the exact combination."""
    examples = examples or []
    for ex in examples:
        if ex.split != "train":
            raise ValueError(f"example {ex.document_id} comes from split '{ex.split}': only train is allowed")
    parts = []
    if author_name:
        parts.append(
            f"Escribe imitando el estilo lingüístico de {author_name} (forma de escribir, no sus opiniones)."
        )
    if profile is not None:
        parts.append("Perfil lingüístico medido:\n" + render_profile(profile, profile_format, compact_keys))
    if examples:
        ex_block = "\n\n".join(f"<ejemplo id='{e.document_id}'>\n{e.text}\n</ejemplo>" for e in examples)
        parts.append(f"Fragmentos de referencia (no copies frases):\n{ex_block}")
    if not parts:
        parts.append("Escribe un texto en español.")
    else:
        parts.append("Escribe un texto nuevo en español con ese estilo.")
    return PromptBundle(
        label,
        "\n\n".join(parts) + "\n\n" + _content_block(card),
        [e.document_id for e in examples],
        profile.get("profile_version") if profile else None,
    )
