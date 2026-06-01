"""A small built-in corpus so the CLI and demo work with zero setup."""
from __future__ import annotations

SAMPLE_DOCS = {
    "token-bucket": "A token bucket rate limiter allows short bursts while bounding the "
                    "average request rate per second.",
    "bloom-filter": "A bloom filter is a probabilistic data structure for fast set "
                    "membership testing using tiny memory with no false negatives.",
    "hyperloglog": "HyperLogLog estimates the number of distinct elements in a large data "
                   "stream using only kilobytes of memory.",
    "bm25": "BM25 ranks documents using term frequency and inverse document frequency with "
            "length normalization for relevance.",
    "consistent-hashing": "Consistent hashing distributes keys across nodes and minimizes "
                          "key movement when a node joins or leaves the cluster.",
    "lru-cache": "An LRU cache evicts the least recently used entry and supports constant "
                 "time get and put operations using a hash map and a linked list.",
    "inverted-index": "An inverted index maps every term to the documents that contain it, "
                      "enabling fast full text search over large collections.",
    "btree": "A B-tree keeps data sorted on disk and allows logarithmic search, insertion, "
             "and deletion, powering relational database indexes.",
}
