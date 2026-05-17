# src/query_processor.py
"""
Query Processor
===============
Processes user search queries through the full NLP pipeline
and returns ranked results with NLP analysis.
"""

from src.preprocessor import (
    clean_text, tokenize_nltk, remove_stopwords,
    get_pos_tags, lemmatize_spacy, stem_porter,
    stem_snowball, preprocess, SPACY_AVAILABLE
)
from src.ranker import rank_documents


def analyze_query(query):
    """Show NLP breakdown of the query — educational output."""
    print(f"\n  {'─'*55}")
    print(f"  🔍 NLP Query Analysis")
    print(f"  {'─'*55}")
    print(f"  Original Query  : {query}")

    cleaned = clean_text(query)
    print(f"  After Regex     : {cleaned}")

    tokens = tokenize_nltk(cleaned)
    print(f"  NLTK Tokens     : {tokens}")

    filtered = remove_stopwords(tokens)
    print(f"  Stop Words Out  : {filtered}")

    pos = get_pos_tags(filtered)
    print(f"  POS Tags        : {pos}")

    porter_stems = stem_porter(filtered)
    print(f"  Porter Stems    : {porter_stems}")

    snowball_stems = stem_snowball(filtered)
    print(f"  Snowball Stems  : {snowball_stems}")

    if SPACY_AVAILABLE:
        lemmas = lemmatize_spacy(cleaned)
        print(f"  SpaCy Lemmas    : {lemmas}")

    print(f"  {'─'*55}")


def search(query, index, docs, method="lemma", top_k=5, show_analysis=False):
    """
    Process query and return ranked results.

    Args:
        query         : user search string
        index         : inverted index
        docs          : document corpus
        method        : preprocessing method
        top_k         : number of results
        show_analysis : show NLP breakdown of query
    """
    if show_analysis:
        analyze_query(query)

    query_tokens = preprocess(query, method=method)

    if not query_tokens:
        print("\n  ⚠️  No valid tokens found in query.\n")
        return

    scores = rank_documents(query_tokens, index, docs, method=method)

    if not scores:
        print("\n  ❌ No matching documents found.\n")
        return

    ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)[:top_k]

    print(f"\n  {'═'*55}")
    print(f"  Query   : '{query}'")
    print(f"  Tokens  : {query_tokens}")
    print(f"  Method  : {method.upper()} | Found: {len(ranked)} result(s)")
    print(f"  {'═'*55}\n")

    for rank, (doc_id, score) in enumerate(ranked, 1):
        print(f"  [{rank}] Score: {score:.4f}  |  Doc #{doc_id}")
        print(f"      {docs[doc_id]}\n")
