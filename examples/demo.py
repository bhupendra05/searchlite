"""Index a small corpus and run a few queries to show BM25 ranking."""
from searchlite import InvertedIndex
from searchlite.corpus import SAMPLE_DOCS


def main():
    idx = InvertedIndex()
    for doc_id, text in SAMPLE_DOCS.items():
        idx.add(doc_id, text)

    print(f"Indexed {idx.num_docs} docs, {idx.vocabulary_size} unique terms, "
          f"avg length {idx.avg_doc_len:.1f}\n")

    for query in [
        "probabilistic memory data structure",
        "rank documents by relevance",
        "distribute keys across nodes",
        "constant time cache",
    ]:
        print(f'🔎 "{query}"')
        for rank, (doc_id, score) in enumerate(idx.search(query, k=3), 1):
            print(f"   {rank}. {doc_id:<20} {score:.2f}")
        print()


if __name__ == "__main__":
    main()
