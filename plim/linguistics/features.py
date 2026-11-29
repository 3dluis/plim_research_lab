"""LinguisticFeatureExtractor: dependency-free stylometric features for Spanish.

Groups: lexical, syntactic (surface proxies), orthographic/punctuation, discursive and
poetic. All measures are computed from the text itself; nothing here infers emotion,
personality or ideology. Rates are normalized per 1,000 tokens (or per sentence) so that
chunks of different length are comparable, but lexical-richness measures still depend on
length and should be compared on equal-size chunks (see ``chunk_by_tokens``).
"""

from __future__ import annotations

import re
import statistics
from collections import Counter
from dataclasses import dataclass

from plim.linguistics.lexicons import (
    CONNECTORS,
    FUNCTION_WORDS,
    PRONOUNS_1PL,
    PRONOUNS_1SG,
    PRONOUNS_2,
    PRONOUNS_3,
    PUNCTUATION,
    SUBORDINATORS,
)
from plim.preprocessing.text import paragraphs, sentences, tokens, verse_lines

VOWELS = "aeiouáéíóúü"


def ttr(toks: list[str]) -> float:
    return len(set(toks)) / len(toks) if toks else 0.0


def mattr(toks: list[str], window: int = 50) -> float:
    """Moving-average type-token ratio (Covington & McFall 2010)."""
    if len(toks) < window:
        return ttr(toks)
    counts = Counter(toks[:window])
    total = len(counts) / window
    n = 1
    for i in range(window, len(toks)):
        out, inc = toks[i - window], toks[i]
        counts[out] -= 1
        if counts[out] == 0:
            del counts[out]
        counts[inc] += 1
        total += len(counts) / window
        n += 1
    return total / n


def _mtld_pass(toks: list[str], threshold: float) -> float:
    factors = 0.0
    types: set[str] = set()
    count = 0
    for t in toks:
        count += 1
        types.add(t)
        if len(types) / count <= threshold:
            factors += 1
            types, count = set(), 0
    if count > 0:
        cur = len(types) / count
        factors += (1 - cur) / (1 - threshold) if cur != 1 else 0
    return len(toks) / factors if factors else float(len(toks))


def mtld(toks: list[str], threshold: float = 0.72) -> float:
    """Bidirectional MTLD (McCarthy & Jarvis 2010)."""
    if not toks:
        return 0.0
    return (_mtld_pass(toks, threshold) + _mtld_pass(toks[::-1], threshold)) / 2


def _count_phrase(text_lower: str, phrase: str) -> int:
    return len(re.findall(rf"(?<!\w){re.escape(phrase)}(?!\w)", text_lower))


def _stats(values: list[float], prefix: str) -> dict[str, float]:
    if not values:
        return {f"{prefix}_mean": 0.0, f"{prefix}_median": 0.0, f"{prefix}_sd": 0.0, f"{prefix}_cv": 0.0}
    mean = statistics.fmean(values)
    sd = statistics.pstdev(values) if len(values) > 1 else 0.0
    return {
        f"{prefix}_mean": mean,
        f"{prefix}_median": float(statistics.median(values)),
        f"{prefix}_sd": sd,
        f"{prefix}_cv": sd / mean if mean else 0.0,
    }


def syllables_es(word: str) -> int:
    """Rough orthographic syllable count (vowel groups). Ignores synalepha and hiatus rules."""
    groups = re.findall(rf"[{VOWELS}]+", word.lower())
    return max(1, len(groups))


@dataclass
class LinguisticFeatureExtractor:
    mattr_window: int = 50
    function_words: tuple[str, ...] = tuple(FUNCTION_WORDS)

    def extract(self, text: str, verse: bool = False) -> dict[str, float]:
        feats: dict[str, float] = {}
        toks = tokens(text)
        n = len(toks) or 1
        per_k = 1000.0 / n
        low = text.lower()
        sents = sentences(text)
        paras = paragraphs(text)

        # Lexical
        counts = Counter(toks)
        feats["n_tokens"] = float(len(toks))
        feats["ttr"] = ttr(toks)
        feats["mattr"] = mattr(toks, self.mattr_window)
        feats["mtld"] = mtld(toks)
        feats["hapax_ratio"] = sum(1 for c in counts.values() if c == 1) / n
        feats["dis_legomena_ratio"] = sum(1 for c in counts.values() if c == 2) / n
        feats["word_len_mean"] = statistics.fmean(len(t) for t in toks) if toks else 0.0
        feats["long_word_ratio"] = sum(1 for t in toks if len(t) >= 7) / n
        fw = set(self.function_words)
        feats["function_word_ratio"] = sum(c for w, c in counts.items() if w in fw) / n

        # Syntactic (surface proxies)
        sent_lens = [float(len(tokens(s))) for s in sents]
        feats.update(_stats(sent_lens, "sent_len"))
        feats["sent_long_ratio"] = sum(1 for x in sent_lens if x >= 40) / (len(sent_lens) or 1)
        feats["sent_short_ratio"] = sum(1 for x in sent_lens if x <= 8) / (len(sent_lens) or 1)
        feats["subordinators_per_k"] = sum(counts[w] for w in SUBORDINATORS) * per_k
        feats["subordinators_per_sent"] = sum(counts[w] for w in SUBORDINATORS) / (len(sents) or 1)
        for cat, items in CONNECTORS.items():
            feats[f"conn_{cat}_per_k"] = sum(_count_phrase(low, p) for p in items) * per_k
        feats["pron_1sg_per_k"] = sum(counts[w] for w in PRONOUNS_1SG) * per_k
        feats["pron_1pl_per_k"] = sum(counts[w] for w in PRONOUNS_1PL) * per_k
        feats["pron_2_per_k"] = sum(counts[w] for w in PRONOUNS_2) * per_k
        feats["pron_3_per_k"] = sum(counts[w] for w in PRONOUNS_3) * per_k
        feats["se_clitic_per_k"] = counts["se"] * per_k
        feats["mente_adverbs_per_k"] = sum(c for w, c in counts.items() if w.endswith("mente")) * per_k

        # Orthographic / punctuation (per 1,000 tokens)
        for name, ch in PUNCTUATION.items():
            feats[f"punct_{name}_per_k"] = text.count(ch) * per_k
        feats["commas_per_sent"] = text.count(",") / (len(sents) or 1)
        letters = [c for c in text if c.isalpha()]
        feats["uppercase_ratio"] = sum(1 for c in letters if c.isupper()) / (len(letters) or 1)
        feats["accented_char_ratio"] = sum(1 for c in letters if c in "áéíóúÁÉÍÓÚ") / (len(letters) or 1)

        # Discursive
        para_lens = [float(len(tokens(p))) for p in paras]
        feats.update(_stats(para_lens, "para_len"))
        feats["rhetorical_questions_per_k"] = len(re.findall(r"¿[^?]{3,}\?", text)) * per_k
        feats["exclamations_per_k"] = len(re.findall(r"¡[^!]{1,}!", text)) * per_k
        feats["dialogue_dash_lines_ratio"] = sum(1 for p in paras if p.startswith(("—", "–", "-"))) / (
            len(paras) or 1
        )
        feats["quotes_per_k"] = (text.count("«") + text.count("“") + text.count('"') / 2) * per_k
        feats["numbers_per_k"] = len(re.findall(r"\d+", text)) * per_k

        if verse:
            feats.update(self.poetic(text))
        return feats

    def poetic(self, text: str) -> dict[str, float]:
        """Verse-level surface features: line length, orthographic syllables, stanza size,
        assonant/consonant end-rhyme rate and an enjambment proxy (line without final punctuation)."""
        lines = verse_lines(text)
        stanzas = [s for s in re.split(r"\n\s*\n", text) if s.strip()]
        sylls = [float(sum(syllables_es(w) for w in tokens(ln))) for ln in lines]
        out: dict[str, float] = {}
        out.update(_stats([float(len(tokens(ln))) for ln in lines], "verse_words"))
        out.update(_stats(sylls, "verse_syll"))
        out["stanza_lines_mean"] = statistics.fmean(len(verse_lines(s)) for s in stanzas) if stanzas else 0.0
        ends = [tokens(ln)[-1] if tokens(ln) else "" for ln in lines]

        def rime(w: str, cons: bool) -> str:
            m = re.search(rf"[{VOWELS}][^{VOWELS}]*[{VOWELS}]?[^{VOWELS}]*$", w)
            tail = m.group(0) if m else w
            return tail if cons else "".join(c for c in tail if c in VOWELS)

        pairs = list(zip(ends, ends[1:], strict=False))
        alt = list(zip(ends, ends[2:], strict=False))
        out["rhyme_consonant_rate"] = sum(
            1 for a, b in pairs + alt if a and rime(a, True) == rime(b, True)
        ) / (len(pairs + alt) or 1)
        out["rhyme_assonant_rate"] = sum(
            1 for a, b in pairs + alt if a and rime(a, False) == rime(b, False)
        ) / (len(pairs + alt) or 1)
        out["enjambment_proxy"] = sum(1 for ln in lines if not re.search(r"[.,;:!?…»]\s*$", ln)) / (
            len(lines) or 1
        )
        return out


def function_word_frequencies(text: str, vocabulary: list[str]) -> dict[str, float]:
    toks = tokens(text)
    n = len(toks) or 1
    c = Counter(toks)
    return {w: c[w] / n for w in vocabulary}
