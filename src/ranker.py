# src/ranker.py
"""
TF-IDF Ranking Module
=====================
Ranks documents by relevance using TF-IDF scoring.

TF  (Term Frequency)         = count(term in doc) / total_terms_in_doc
IDF (Inverse Document Freq)  = log(total_docs / docs_containing_term)
TF-IDF Score                 = TF × IDF

Higher score = more relevant document for the query.
"""

import math
from collections import defaultdict
from src.preprocessor import preprocess


def tf(term_freq, total_terms):
    """Term Frequency — how often term appears in this document."""
    return term_freq / total_terms if total_terms > 0 else 0


def idf(term, index, total_docs):
    """
    Inverse Document Frequency — penalizes common terms.
    Rare terms get higher IDF score.
    """
    doc_freq = len(index.get(term, {}))
    return math.log(total_docs / (1 + doc_freq)) if doc_freq > 0 else 0


def rank_documents(query_tokens, index, docs, method="lemma"):
    """
    Compute TF-IDF score for each document matching the query.

    Args:
        query_tokens : preprocessed query terms
        index        : inverted index
        docs         : original document corpus
        method       : preprocessing method used

    Returns:
        dict {doc_id: tfidf_score}
    """
    scores    = defaultdict(float)
    total_docs = len(docs)

    for token in query_tokens:
        if token not in index:
            continue

        idf_score = idf(token, index, total_docs)

        for doc_id, freq in index[token].items():
            total_terms = len(preprocess(docs[doc_id], method=method))
            tf_score    = tf(freq, total_terms)
            scores[doc_id] += tf_score * idf_score

    return scores
