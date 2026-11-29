"""LinkedIn cards for the series "El ADN lingüístico humano en la era de la IA" (1080 x 1350, 4:5).

Every card is rendered from code: statistical panels read results/metrics files, conceptual panels
are labelled "Infografía conceptual / Conceptual infographic". Each card writes PNG + SVG and a
metadata record (experiment id, data source, commit, sample size, metric, method, limitation,
script) that goes into the part's figure_data.json.

Palette (publications/linkedin/visual_identity.yaml): navy background, white primary text,
#94A3B8 secondary text, cyan #00B8D9 for the focal data series, slate #64748B for context data.
"""

from __future__ import annotations

import datetime as dt
import subprocess
import textwrap
from collections.abc import Callable
from dataclasses import asdict, dataclass, field
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.figure import Figure  # noqa: E402

from plim.paths import ROOT  # noqa: E402

NAVY, CYAN, WHITE, GRAY, SLATE, GRID = "#0B1729", "#00B8D9", "#FFFFFF", "#94A3B8", "#64748B", "#1E2A3D"
SERIES = {"es": "El ADN lingüístico humano en la era de la IA", "en": "Human Linguistic DNA in the Age of AI"}
PART = {"es": "Parte", "en": "Part"}
CONCEPTUAL = {
    "es": "Infografía conceptual (no muestra datos experimentales)",
    "en": "Conceptual infographic (no experimental data shown)",
}


@dataclass
class CardMeta:
    figure_id: str
    part: int
    lang: str
    kind: str  # "data" | "conceptual"
    experiment_id: str = ""
    data_source: str = ""
    data_commit: str = ""
    model: str = ""
    sample_size: str = ""
    metric: str = ""
    unit: str = ""
    method: str = ""
    limitations: str = ""
    generated_at: str = field(default_factory=lambda: dt.datetime.now(dt.UTC).isoformat(timespec="seconds"))
    script: str = ""
    files: list[str] = field(default_factory=list)


def head_commit() -> str:
    out = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True)
    return out.stdout.strip()


def style_axes(ax) -> None:
    ax.set_facecolor(NAVY)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(SLATE)
    ax.tick_params(colors=GRAY, length=0, labelsize=13)
    ax.xaxis.grid(True, color=GRID, linewidth=1)
    ax.set_axisbelow(True)


def num(v: float, lang: str, digits: int = 2) -> str:
    txt = f"{v:.{digits}f}"
    return txt.replace(".", ",") if lang == "es" else txt


def render_card(
    out_dir: Path,
    stem: str,
    lang: str,
    part: int,
    title: str,
    subtitle: str,
    draw: Callable[[Figure], None],
    footer: str,
    meta: CardMeta,
) -> CardMeta:
    """Draw a 1080x1350 card: header (series, part, title), body (``draw``), footer (source)."""
    fig = plt.figure(figsize=(10.8, 13.5), dpi=100, facecolor=NAVY)
    fig.text(0.06, 0.955, "PLIM RESEARCH LAB", color=CYAN, fontsize=14, fontweight="bold")
    fig.text(0.94, 0.955, f"{PART[lang]} {part:02d}/10", color=GRAY, fontsize=14, ha="right")
    fig.text(0.06, 0.93, SERIES[lang], color=GRAY, fontsize=12.5)
    fig.text(0.06, 0.875, title, color=WHITE, fontsize=27, fontweight="bold", va="center", wrap=True)
    fig.text(0.06, 0.825, subtitle, color=GRAY, fontsize=14.5, va="center", wrap=True)
    draw(fig)
    if meta.kind == "conceptual":
        fig.text(0.06, 0.105, CONCEPTUAL[lang], color=CYAN, fontsize=12)
    fig.text(
        0.06,
        0.018,
        "\n".join(textwrap.wrap(footer, 122)),
        color=GRAY,
        fontsize=10.5,
        va="bottom",
        linespacing=1.4,
    )
    fig.text(0.94, 0.93, "github.com/3dluis/plim_research_lab", color=SLATE, fontsize=11, ha="right")
    out_dir.mkdir(parents=True, exist_ok=True)
    files = []
    for ext in ("png", "svg"):
        p = out_dir / f"{stem}.{lang}.{ext}"
        fig.savefig(p, dpi=100, facecolor=NAVY)
        files.append(str(p.relative_to(ROOT)))
    plt.close(fig)
    meta.files = files
    return meta


def as_dict(metas: list[CardMeta]) -> list[dict]:
    return [asdict(m) for m in metas]
