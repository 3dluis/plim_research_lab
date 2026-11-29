"""Text normalization, segmentation and duplicate detection.

Two representations are kept:

* diplomatic: the extracted text with only encoding repairs (Unicode NFC, line endings).
  Historical spelling, accents and punctuation are untouched.
* normalized: diplomatic text plus *demonstrable* digitization repairs: end-of-line
  hyphenation, isolated page numbers, repeated running headers, invisible Unicode controls.
  Vocabulary is never modernized.

Every repair is counted so the transformation can be reported.
"""

from __future__ import annotations

import re
import unicodedata
from collections import Counter
from dataclasses import dataclass, field

INVISIBLE = re.compile("[​‌‍⁠﻿­]")
HYPHEN_BREAK = re.compile(r"(\w)-[ \t]*\n[ \t]*(\w)")
PAGE_NUMBER_LINE = re.compile(r"^\s*[-–—]?\s*\d{1,4}\s*[-–—]?\s*$")
SENTENCE_END = re.compile(r"(?<=[.!?…»])\s+(?=[¡¿«\"“A-ZÁÉÍÓÚÑÜ])")
WORD = re.compile(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+(?:['’][A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+)?")


@dataclass
class NormalizationReport:
    hyphenations_joined: int = 0
    page_numbers_removed: int = 0
    running_headers_removed: int = 0
    invisible_chars_removed: int = 0
    removed_header_strings: list[str] = field(default_factory=list)
    head_keys: Counter[str] = field(default_factory=Counter, repr=False)


def to_diplomatic(text: str) -> str:
    """Encoding-level repairs only."""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    return unicodedata.normalize("NFC", text)


def _head_key(line: str) -> str:
    """Running-head key: the line without page numbers, punctuation or case."""
    return re.sub(r"[^a-záéíóúüñ ]", "", line.lower()).strip()


def is_paged_running_head(line: str, key_counts: Counter[str]) -> bool:
    """A short line carrying a page number whose text part recurs (``DRAMA HORRENDO. 5``,
    ``11 NOTICIA BIOGRÁFICA.``, ``¡profanación! 85``). Body lines rarely start or end with a bare
    1-3 digit number *and* repeat their remaining words three or more times."""
    s = line.strip()
    if not (4 <= len(s) <= 70) or not re.search(r"(^\W{0,3}[\dxivlXIVL]{1,4}\b|\b\d{1,3}\W{0,3}$)", s):
        return False
    key = _head_key(s)
    return len(key) >= 3 and key_counts[key] >= 3


def to_normalized(
    text: str,
    header_min_repeats: int = 5,
    headers: set[str] | None = None,
    head_keys: Counter[str] | None = None,
) -> tuple[str, NormalizationReport]:
    """Normalize digitization artifacts. ``headers``/``head_keys`` let a caller reuse the running
    heads detected on a whole book when normalizing one of its chapters."""
    rep = NormalizationReport()
    text = to_diplomatic(text)
    rep.invisible_chars_removed = len(INVISIBLE.findall(text))
    text = INVISIBLE.sub("", text)

    lines = text.split("\n")
    if headers is None:
        # Running headers: short lines repeated many times verbatim (e.g. book title on each page).
        counts = Counter(line.strip() for line in lines if 0 < len(line.strip()) <= 60)
        headers = {
            s
            for s, c in counts.items()
            if c >= header_min_repeats and not PAGE_NUMBER_LINE.match(s) and not re.search(r"[.,;:\-–—]$", s)
        }
    if head_keys is None:
        head_keys = Counter(
            _head_key(line) for line in lines if re.search(r"\d", line) and len(line.strip()) <= 70
        )
    kept: list[str] = []
    for line in lines:
        s = line.strip()
        if PAGE_NUMBER_LINE.match(s) and s:
            rep.page_numbers_removed += 1
            continue
        if s in headers or is_paged_running_head(s, head_keys):
            rep.running_headers_removed += 1
            continue
        kept.append(line)
    rep.removed_header_strings = sorted(headers)
    rep.head_keys = head_keys
    text = "\n".join(kept)

    rep.hyphenations_joined = len(HYPHEN_BREAK.findall(text))
    text = HYPHEN_BREAK.sub(r"\1\2", text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    return text, rep


def paragraphs(text: str) -> list[str]:
    """Paragraphs are blank-line separated blocks; single newlines inside are line wraps."""
    blocks = [re.sub(r"\s*\n\s*", " ", b).strip() for b in re.split(r"\n\s*\n", text)]
    return [b for b in blocks if b]


def verse_lines(text: str) -> list[str]:
    return [ln.strip() for ln in text.split("\n") if ln.strip()]


def sentences(text: str) -> list[str]:
    out: list[str] = []
    for para in paragraphs(text):
        out.extend(s.strip() for s in SENTENCE_END.split(para) if s.strip())
    return out


def tokens(text: str, lower: bool = True) -> list[str]:
    words = WORD.findall(text)
    return [w.lower() for w in words] if lower else words


def chunk_by_tokens(text: str, size: int = 1000, min_size: int | None = None) -> list[str]:
    """Split on paragraph boundaries into chunks of about ``size`` word tokens.

    Paragraph-aligned chunks keep punctuation and paragraph features meaningful. Trailing
    chunks shorter than ``min_size`` (default size/2) are merged into the previous one.
    """
    min_size = size // 2 if min_size is None else min_size
    chunks: list[list[str]] = []
    cur: list[str] = []
    n = 0
    for para in paragraphs(text):
        k = len(tokens(para))
        cur.append(para)
        n += k
        if n >= size:
            chunks.append(cur)
            cur, n = [], 0
    if cur:
        if chunks and n < min_size:
            chunks[-1].extend(cur)
        else:
            chunks.append(cur)
    return ["\n\n".join(c) for c in chunks if c]


def shingles(text: str, k: int = 5) -> set[str]:
    toks = tokens(text)
    return {" ".join(toks[i : i + k]) for i in range(max(0, len(toks) - k + 1))}


def jaccard(a: set[str], b: set[str]) -> float:
    if not a and not b:
        return 1.0
    return len(a & b) / len(a | b)


def near_duplicates(
    texts: dict[str, str], threshold: float = 0.5, k: int = 5
) -> list[tuple[str, str, float]]:
    """Pairs whose word 5-gram Jaccard similarity exceeds ``threshold``.

    Used to detect the same work digitized from two editions, or a chapter duplicated
    inside a compilation. Quadratic, which is acceptable for a corpus of hundreds of units.
    """
    sh = {key: shingles(t, k) for key, t in texts.items()}
    keys = sorted(sh)
    out = []
    for i, a in enumerate(keys):
        for b in keys[i + 1 :]:
            j = jaccard(sh[a], sh[b])
            if j >= threshold:
                out.append((a, b, j))
    return out
