# main.py
"""
NLP Search Engine
=================
Author  : Nirmal Mewada
College : Sitare University, Lucknow
Course  : Search Engines and Information Retrieval

NLP Tools Used:
  - SpaCy  : Tokenization, Lemmatization, POS Tagging
  - NLTK   : Stemming (Porter & Snowball), Stop Words, POS Tags
  - Regex  : Text Cleaning and Pattern Matching

IR Concepts:
  - Inverted Index
  - TF-IDF Ranking
  - Query Processing
"""

from data.corpus import documents
from src.indexer import build_inverted_index, print_index_stats
from src.query_processor import search, analyze_query


BANNER = """
╔══════════════════════════════════════════════════════╗
║         NLP SEARCH ENGINE                           ║
║         Built by Nirmal Mewada                      ║
║         Sitare University | IR Course               ║
╠══════════════════════════════════════════════════════╣
║  NLP Tools : SpaCy + NLTK + Regex                   ║
║  IR Concepts: Inverted Index + TF-IDF Ranking       ║
╚══════════════════════════════════════════════════════╝
"""

MENU = """
  Options:
  [1] Search  (Lemmatization - SpaCy)
  [2] Search  (Porter Stemmer - NLTK)
  [3] Search  (Snowball Stemmer - NLTK)
  [4] Analyze query (NLP breakdown)
  [5] Show index stats
  [6] Quit
"""

METHOD_MAP = {
    "1": "lemma",
    "2": "porter",
    "3": "snowball",
}


def main():
    print(BANNER)

    # Build index using lemmatization by default
    print("  ⚙️  Building inverted index...")
    index_lemma    = build_inverted_index(documents, method="lemma")
    index_porter   = build_inverted_index(documents, method="porter")
    index_snowball = build_inverted_index(documents, method="snowball")

    index_map = {
        "lemma":    index_lemma,
        "porter":   index_porter,
        "snowball": index_snowball,
    }
    print("  ✅ Index ready!\n")

    while True:
        print(MENU)
        choice = input("  Enter choice (1-6): ").strip()

        if choice == "6":
            print("\n  Goodbye! 👋\n")
            break

        elif choice in ["1", "2", "3"]:
            method = METHOD_MAP[choice]
            query  = input(f"\n  [{method.upper()}] Enter search query: ").strip()
            if query:
                search(
                    query,
                    index_map[method],
                    documents,
                    method=method,
                    top_k=5,
                    show_analysis=False
                )

        elif choice == "4":
            query = input("\n  Enter query to analyze: ").strip()
            if query:
                analyze_query(query)

        elif choice == "5":
            print_index_stats(index_lemma, documents)

        else:
            print("\n  ⚠️  Invalid choice. Enter 1-6.\n")


if __name__ == "__main__":
    main()
