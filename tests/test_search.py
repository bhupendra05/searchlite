"""Tests for tokenization and BM25 ranking behaviour."""
from searchlite import InvertedIndex, tokenize


# ── Tokenizer ─────────────────────────────────────────────────────────────────
def test_tokenize_lowercases_and_drops_stopwords():
    assert tokenize("The Quick, Brown FOX!") == ["quick", "brown", "fox"]


def test_tokenize_min_length():
    assert "a" not in tokenize("a big ox", min_len=2)


# ── Indexing ──────────────────────────────────────────────────────────────────
def test_index_stats():
    idx = InvertedIndex()
    idx.add("d1", "quick brown fox")
    idx.add("d2", "lazy dog sleeps")
    assert idx.num_docs == 2
    assert idx.avg_doc_len == 3.0


def test_search_returns_relevant_doc():
    idx = InvertedIndex()
    idx.add("d1", "the quick brown fox")
    idx.add("d2", "the lazy dog sleeps")
    results = idx.search("fox")
    assert results and results[0][0] == "d1"
    assert "d2" not in dict(results)


# ── BM25 properties ───────────────────────────────────────────────────────────
def test_rarer_term_has_higher_idf():
    idx = InvertedIndex()
    idx.add("d1", "quick brown fox")
    idx.add("d2", "quick lazy dog")
    idx.add("d3", "quick happy cat")
    # "quick" is in all 3 docs; "fox" in only 1 -> fox is rarer -> higher idf
    assert idx.idf("fox") > idx.idf("quick")


def test_more_occurrences_ranks_higher():
    idx = InvertedIndex()
    idx.add("once", "fox appears here just one time among other words")
    idx.add("many", "fox fox fox fox dominates this document about a fox")
    results = dict(idx.search("fox"))
    assert results["many"] > results["once"]


def test_length_normalization_favours_shorter_doc():
    idx = InvertedIndex()
    idx.add("short", "machine learning")
    idx.add("long", "machine learning " + "padding word here also more text " * 6)
    results = idx.search("machine learning")
    assert results[0][0] == "short"   # same terms, shorter doc wins


def test_update_document():
    idx = InvertedIndex()
    idx.add("d1", "alpha beta")
    idx.add("d1", "gamma delta")          # replace
    assert idx.num_docs == 1
    assert idx.search("alpha") == []
    assert idx.search("gamma")[0][0] == "d1"


def test_empty_query_and_empty_index():
    idx = InvertedIndex()
    assert idx.search("anything") == []
    idx.add("d1", "hello world")
    assert idx.search("") == []
    assert idx.search("missingterm") == []
