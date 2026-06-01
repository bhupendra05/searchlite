"""searchlite — a tiny full-text search engine (inverted index + BM25)."""
from __future__ import annotations

from .index import InvertedIndex
from .tokenize import tokenize

__version__ = "0.1.0"
__all__ = ["InvertedIndex", "tokenize"]
