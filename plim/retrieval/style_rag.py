"""Local Style RAG index with separate semantic and stylistic representations.

* semantic vector: TF-IDF over content words (what the text says).
* style vector: standardized handcrafted features (how it is written).

The index refuses any chunk whose split is not ``train``. Retrieval modes: ``random``,
``semantic``, ``style`` and ``hybrid`` (weighted). Dense embeddings (sentence-transformers,
LUAR, STAR) can replace either vector later through the same interface.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

from plim.linguistics.lexicons import FUNCTION_WORDS


@dataclass
class IndexedChunk:
    chunk_id: str
    author_id: str
    genre: str
    split: str
    text: str
    features: dict[str, float]


class StyleRAGIndex:
    def __init__(self, chunks: list[IndexedChunk]):
        bad = [c.chunk_id for c in chunks if c.split != "train"]
        if bad:
            raise ValueError(f"non-train chunks cannot be indexed: {bad[:5]}")
        if not chunks:
            raise ValueError("empty index")
        self.chunks = chunks
        self.vec = TfidfVectorizer(stop_words=list(FUNCTION_WORDS), sublinear_tf=True, min_df=1)
        self.sem = self.vec.fit_transform([c.text for c in chunks])
        self.keys = sorted(k for k in chunks[0].features if k != "n_tokens")
        x = np.array([[c.features.get(k, 0.0) for k in self.keys] for c in chunks])
        self.mu, self.sd = x.mean(0), x.std(0)
        self.sd[self.sd == 0] = 1
        self.sty = (x - self.mu) / self.sd

    def _style_q(self, feats: dict[str, float]) -> np.ndarray:
        return (np.array([feats.get(k, 0.0) for k in self.keys]) - self.mu) / self.sd

    def search(
        self,
        k: int = 3,
        mode: str = "style",
        author_id: str | None = None,
        genre: str | None = None,
        query_text: str = "",
        query_features: dict[str, float] | None = None,
        semantic_weight: float = 0.3,
        seed: int = 0,
    ) -> list[IndexedChunk]:
        cand = [
            i
            for i, c in enumerate(self.chunks)
            if (author_id is None or c.author_id == author_id) and (genre is None or c.genre == genre)
        ]
        if not cand:
            return []
        if mode == "random":
            rng = np.random.default_rng(seed)
            return [self.chunks[i] for i in rng.choice(cand, size=min(k, len(cand)), replace=False)]
        sem_s = np.zeros(len(cand))
        sty_s = np.zeros(len(cand))
        if mode in ("semantic", "hybrid") and query_text:
            q = self.vec.transform([query_text])
            sem_s = (self.sem[cand] @ q.T).toarray().ravel()
        if mode in ("style", "hybrid"):
            # Default style query: the author's own centroid (most typical chunks).
            qv = self.sty[cand].mean(0) if query_features is None else self._style_q(query_features)
            d = np.linalg.norm(self.sty[cand] - qv, axis=1)
            sty_s = -d
        if mode == "semantic":
            score = sem_s
        elif mode == "style":
            score = sty_s
        else:
            z = (sty_s - sty_s.mean()) / (sty_s.std() or 1)
            zs = (sem_s - sem_s.mean()) / (sem_s.std() or 1)
            score = (1 - semantic_weight) * z + semantic_weight * zs
        order = np.argsort(-score)[:k]
        return [self.chunks[cand[i]] for i in order]
