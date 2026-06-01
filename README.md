# searchlite 🔎

**A full-text search engine in ~150 lines — inverted index + BM25 ranking.**

This is how real search works under the hood. `searchlite` tokenizes documents, builds an
**inverted index**, and ranks results with **BM25** — the default scoring function in Lucene,
Elasticsearch, and Solr. Pure Python, zero dependencies.

```python
from searchlite import InvertedIndex

idx = InvertedIndex()
idx.add("doc1", "A bloom filter tests set membership in tiny memory")
idx.add("doc2", "BM25 ranks documents by term and document frequency")

idx.search("memory efficient membership")
# [('doc1', 1.83)]   ← ranked by relevance, with scores
```

## What it does

1. **Tokenize** — lowercase, split on non-alphanumerics, drop stopwords.
2. **Inverted index** — `term → {doc_id: term_frequency}`, plus document lengths.
3. **BM25 ranking** — score every matching document and return the top-k.

## The BM25 score

For a query term *t* in document *d*:

```
score(t, d) = IDF(t) · ( tf · (k1 + 1) ) / ( tf + k1 · (1 − b + b · |d| / avgdl) )

IDF(t) = ln( 1 + (N − n + 0.5) / (n + 0.5) )
```

Three ideas that make it better than naive TF-IDF — and great interview talking points:

- **Term-frequency saturation** (`k1`): the 10th occurrence of a word adds far less than the
  2nd. More isn't linearly better.
- **Length normalization** (`b`): a short doc that mentions your term is more relevant than a
  long doc that mentions it once by chance.
- **IDF**: rare words carry more signal than common ones.

## CLI

```bash
# search the built-in sample corpus
searchlite "probabilistic memory data structure"

# index your own folder of .txt files
searchlite --corpus ./docs "deployment rollback strategy"
```

## Install & try

```bash
pip install searchlite
python -m pytest            # verifies ranking behaviour
python examples/demo.py     # ranked results on a sample corpus
```

## License

MIT
