# src/indexer.py
"""
Inverted Index Builder
======================
Builds a term → {doc_id: frequency} mapping
for fast document retrieval.

How it works:
  "Python is great" → tokens: ['python', 'great']
  index['python'] = {1: 2, 3: 1}  (doc1 has 2 occurrences, doc3 has 1)
"""

from collections import defaultdict
from src.preprocessor import preprocess


def build_inverted_index(docs, method="lemma"):
    """
    Build inverted index from document corpus.

    Args:
        docs   : dict {doc_id: text}
        method : preprocessing method (lemma/porter/snowball)

    Returns:
        dict {term: {doc_id: term_frequency}}
    """
    index = defaultdict(lambda: defaultdict(int))

    for doc_id, text in docs.items():
        tokens = preprocess(text, method=method)
        for token in tokens:
            index[token][doc_id] += 1

    return index


def print_index_stats(index, docs):
    """Print basic statistics about the built index."""
    print(f"\n  📊 Index Statistics:")
    print(f"     Documents indexed : {len(docs)}")
    print(f"     Unique terms      : {len(index)}")
    avg = sum(len(v) for v in index.values()) / len(index) if index else 0
    print(f"     Avg docs per term : {avg:.1f}")
