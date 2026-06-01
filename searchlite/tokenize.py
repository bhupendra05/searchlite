"""Tokenization: lowercase, split on non-alphanumerics, drop stopwords."""
from __future__ import annotations

import re
from typing import List

_TOKEN = re.compile(r"[a-z0-9]+")

STOPWORDS = {
    "a", "an", "the", "and", "or", "but", "if", "then", "else", "of", "to", "in",
    "on", "at", "by", "for", "with", "as", "is", "are", "was", "were", "be", "been",
    "being", "it", "its", "this", "that", "these", "those", "from", "into", "out",
    "up", "down", "over", "under", "again", "further", "so", "than", "too", "very",
    "can", "will", "just", "not", "no", "do", "does", "did", "has", "have", "had",
    "i", "you", "he", "she", "we", "they", "them", "his", "her", "their", "our",
}


def tokenize(text: str, remove_stopwords: bool = True, min_len: int = 2) -> List[str]:
    """Split text into normalized terms."""
    tokens = _TOKEN.findall(text.lower())
    out: List[str] = []
    for t in tokens:
        if len(t) < min_len:
            continue
        if remove_stopwords and t in STOPWORDS:
            continue
        out.append(t)
    return out
