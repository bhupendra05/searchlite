"""Command-line entrypoint: `searchlite`."""
from __future__ import annotations

import argparse
import glob
import os
import sys
from typing import Optional, Sequence

from .corpus import SAMPLE_DOCS
from .index import InvertedIndex


def _load_corpus(index: InvertedIndex, corpus_dir: Optional[str]) -> int:
    if corpus_dir:
        paths = sorted(glob.glob(os.path.join(corpus_dir, "*.txt")))
        if not paths:
            raise FileNotFoundError(f"No .txt files found in {corpus_dir}")
        for path in paths:
            with open(path, "r", encoding="utf-8", errors="replace") as f:
                index.add(os.path.basename(path), f.read())
        return len(paths)
    for doc_id, text in SAMPLE_DOCS.items():
        index.add(doc_id, text)
    return len(SAMPLE_DOCS)


def main(argv: Optional[Sequence[str]] = None) -> int:
    p = argparse.ArgumentParser(
        prog="searchlite",
        description="Full-text search with an inverted index + BM25 ranking.",
    )
    p.add_argument("query", nargs="+", help="Search query")
    p.add_argument("--corpus", default=None, help="Folder of .txt files (default: sample corpus)")
    p.add_argument("--top", type=int, default=5, help="Number of results (default: 5)")
    args = p.parse_args(argv)

    index = InvertedIndex()
    try:
        n = _load_corpus(index, args.corpus)
    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 3

    query = " ".join(args.query)
    results = index.search(query, k=args.top)

    print(f'\nSearched {n} documents for: "{query}"\n')
    if not results:
        print("  No matches.")
        return 0
    for rank, (doc_id, score) in enumerate(results, 1):
        snippet = index.document(doc_id)
        if len(snippet) > 90:
            snippet = snippet[:90].rsplit(" ", 1)[0] + "…"
        print(f"  {rank}. {doc_id}  (score {score:.2f})")
        print(f"     {snippet}")
    print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
