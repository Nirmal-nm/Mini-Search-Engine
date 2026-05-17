# tests/test_nlp.py
"""
Unit Tests for NLP Search Engine
Tests all NLP modules individually.
"""

import sys
sys.path.insert(0, '..')

from src.preprocessor import clean_text, remove_stopwords, stem_porter, stem_snowball
from src.indexer import build_inverted_index
from src.ranker import rank_documents

test_docs = {
    1: "Python machine learning is amazing and powerful",
    2: "Web development with Python Flask and Django",
    3: "Machine learning and deep learning neural networks",
}


def test_regex_cleaner():
    result = clean_text("Hello, World! 123 #NLP")
    assert "123" not in result
    assert "," not in result
    print("  ✅ Regex cleaner test passed")


def test_stopword_removal():
    tokens = ["python", "is", "the", "best", "language", "for", "nlp"]
    result = remove_stopwords(tokens)
    assert "is"  not in result
    assert "the" not in result
    assert "python" in result
    print("  ✅ Stop word removal test passed")


def test_porter_stemmer():
    tokens = ["running", "learning", "machines"]
    result = stem_porter(tokens)
    assert "run"  in result
    assert "learn" in result
    print("  ✅ Porter stemmer test passed")


def test_snowball_stemmer():
    tokens = ["running", "programming", "searching"]
    result = stem_snowball(tokens)
    assert "run" in result
    print("  ✅ Snowball stemmer test passed")


def test_inverted_index():
    index = build_inverted_index(test_docs, method="porter")
    assert len(index) > 0
    print(f"  ✅ Inverted index test passed ({len(index)} terms)")


def test_ranking():
    index  = build_inverted_index(test_docs, method="porter")
    scores = rank_documents(["machine", "learn"], index, test_docs, method="porter")
    assert len(scores) > 0
    top = max(scores, key=scores.get)
    assert top in [1, 2, 3]
    print(f"  ✅ Ranking test passed (top doc: #{top})")


if __name__ == "__main__":
    print("\n  Running NLP Search Engine Tests...\n")
    test_regex_cleaner()
    test_stopword_removal()
    test_porter_stemmer()
    test_snowball_stemmer()
    test_inverted_index()
    test_ranking()
    print("\n  ✅ All tests passed!\n")
