"""Inverted index with BM25 ranking."""
from __future__ import annotations

import math
from collections import defaultdict
from typing import Dict, List, Tuple

from .tokenize import tokenize


class InvertedIndex:
    """An in-memory full-text index.

    Stores ``term -> {doc_id: term_frequency}`` plus each document's length, and ranks
    queries with Okapi BM25. ``k1`` controls term-frequency saturation; ``b`` controls how
    strongly document length is normalized.
    """

    def __init__(self, k1: float = 1.5, b: float = 0.75):
        self.k1 = float(k1)
        self.b = float(b)
        self._postings: Dict[str, Dict[str, int]] = defaultdict(dict)
        self._doc_len: Dict[str, int] = {}
        self._docs: Dict[str, str] = {}
        self._total_len = 0

    # ── stats ─────────────────────────────────────────────────────────────────
    @property
    def num_docs(self) -> int:
        return len(self._doc_len)

    @property
    def avg_doc_len(self) -> float:
        return self._total_len / self.num_docs if self.num_docs else 0.0

    @property
    def vocabulary_size(self) -> int:
        return len(self._postings)

    # ── indexing ──────────────────────────────────────────────────────────────
    def add(self, doc_id: str, text: str) -> None:
        """Add (or replace) a document."""
        if doc_id in self._doc_len:
            self._remove(doc_id)

        terms = tokenize(text)
        tf: Dict[str, int] = {}
        for t in terms:
            tf[t] = tf.get(t, 0) + 1
        for term, count in tf.items():
            self._postings[term][doc_id] = count

        self._doc_len[doc_id] = len(terms)
        self._docs[doc_id] = text
        self._total_len += len(terms)

    def _remove(self, doc_id: str) -> None:
        for term in list(self._postings):
            postings = self._postings[term]
            if doc_id in postings:
                del postings[doc_id]
                if not postings:
                    del self._postings[term]
        self._total_len -= self._doc_len.get(doc_id, 0)
        self._doc_len.pop(doc_id, None)
        self._docs.pop(doc_id, None)

    def document(self, doc_id: str) -> str:
        return self._docs.get(doc_id, "")

    # ── ranking ───────────────────────────────────────────────────────────────
    def idf(self, term: str) -> float:
        n = len(self._postings.get(term, {}))
        if n == 0:
            return 0.0
        return math.log(1 + (self.num_docs - n + 0.5) / (n + 0.5))

    def search(self, query: str, k: int = 10) -> List[Tuple[str, float]]:
        """Return up to ``k`` ``(doc_id, score)`` pairs, highest BM25 score first."""
        if self.num_docs == 0:
            return []
        avgdl = self.avg_doc_len or 1.0
        scores: Dict[str, float] = defaultdict(float)

        for term in set(tokenize(query)):
            postings = self._postings.get(term)
            if not postings:
                continue
            idf = self.idf(term)
            for doc_id, tf in postings.items():
                dl = self._doc_len[doc_id]
                denom = tf + self.k1 * (1 - self.b + self.b * dl / avgdl)
                scores[doc_id] += idf * (tf * (self.k1 + 1)) / denom

        ranked = sorted(scores.items(), key=lambda kv: (-kv[1], kv[0]))
        return ranked[:k]
