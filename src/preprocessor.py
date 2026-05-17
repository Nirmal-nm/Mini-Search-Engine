# src/preprocessor.py
"""
NLP Text Preprocessor
======================
Uses NLTK and SpaCy for:
- Tokenization        (splitting text into words)
- Stop Word Removal   (filtering common words)
- Stemming            (Porter Stemmer via NLTK)
- Lemmatization       (SpaCy lemmatizer)
- POS Tagging         (Part of Speech via NLTK)
- Regex Cleaning      (removing special characters)

Concepts from:
  - Spacy Basics & Tokenization
  - Stemming & Lemmatization (NLTK + SpaCy)
  - Stop Words
  - Regular Expressions
"""

import re
import nltk
import spacy

from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, SnowballStemmer
from nltk.tokenize import word_tokenize
from nltk import pos_tag

# Download required NLTK data (run once)
nltk.download('punkt',                    quiet=True)
nltk.download('punkt_tab',               quiet=True)
nltk.download('stopwords',               quiet=True)
nltk.download('wordnet',                 quiet=True)
nltk.download('averaged_perceptron_tagger', quiet=True)

# Load SpaCy model
try:
    nlp = spacy.load("en_core_web_sm")
    SPACY_AVAILABLE = True
except OSError:
    SPACY_AVAILABLE = False
    print("[Warning] SpaCy model not found. Run: python -m spacy download en_core_web_sm")

# NLTK Stemmers
porter   = PorterStemmer()
snowball = SnowballStemmer("english")

# NLTK Stop Words
STOP_WORDS = set(stopwords.words("english"))


# ─────────────────────────────────────────────────────────
# 1. REGEX CLEANING
# ─────────────────────────────────────────────────────────

def clean_text(text):
    """
    Remove special characters and digits using Regex.
    Keeps only alphabetic words.
    Example: "Hello, World! 123" → "Hello World"
    """
    text = re.sub(r'[^a-zA-Z\s]', '', text)   # remove non-alphabetic
    text = re.sub(r'\s+', ' ', text).strip()   # remove extra spaces
    return text.lower()


# ─────────────────────────────────────────────────────────
# 2. TOKENIZATION (NLTK)
# ─────────────────────────────────────────────────────────

def tokenize_nltk(text):
    """
    Tokenize text using NLTK word_tokenize.
    Splits text into list of word tokens.
    Example: "I love Python" → ['I', 'love', 'Python']
    """
    return word_tokenize(text)


# ─────────────────────────────────────────────────────────
# 3. STOP WORD REMOVAL (NLTK)
# ─────────────────────────────────────────────────────────

def remove_stopwords(tokens):
    """
    Remove common English stop words using NLTK.
    SpaCy has 326 built-in stop words; NLTK has similar list.
    Example: ['I', 'love', 'the', 'python'] → ['love', 'python']
    """
    return [t for t in tokens if t.lower() not in STOP_WORDS and len(t) > 2]


# ─────────────────────────────────────────────────────────
# 4. POS TAGGING (NLTK)
# ─────────────────────────────────────────────────────────

def get_pos_tags(tokens):
    """
    Get Part of Speech tags for each token using NLTK.
    NN=Noun, VB=Verb, JJ=Adjective, RB=Adverb etc.
    Example: [('Python', 'NNP'), ('is', 'VBZ'), ('great', 'JJ')]
    """
    return pos_tag(tokens)


# ─────────────────────────────────────────────────────────
# 5. STEMMING (NLTK - Porter & Snowball)
# ─────────────────────────────────────────────────────────

def stem_porter(tokens):
    """
    Apply Porter Stemmer (NLTK) to reduce words to root form.
    Example: ['running', 'learning', 'fairly'] → ['run', 'learn', 'fairli']
    Note: Porter can give unusual stems like 'fairli'
    """
    return [porter.stem(t) for t in tokens]

def stem_snowball(tokens):
    """
    Apply Snowball Stemmer — improved version of Porter.
    Example: ['running', 'relational'] → ['run', 'relat']
    More accurate than Porter for most cases.
    """
    return [snowball.stem(t) for t in tokens]


# ─────────────────────────────────────────────────────────
# 6. LEMMATIZATION (SpaCy)
# ─────────────────────────────────────────────────────────

def lemmatize_spacy(text):
    """
    Lemmatize text using SpaCy.
    Unlike stemming, lemmatization uses context and grammar.
    Example: 'was' → 'be', 'running' → 'run', 'mice' → 'mouse'
    """
    if not SPACY_AVAILABLE:
        # fallback to basic tokenization
        return text.lower().split()

    doc = nlp(text)
    return [token.lemma_.lower() for token in doc
            if not token.is_stop and not token.is_punct and len(token.text) > 2]


# ─────────────────────────────────────────────────────────
# 7. FULL PIPELINE
# ─────────────────────────────────────────────────────────

def preprocess(text, method="lemma"):
    """
    Full NLP preprocessing pipeline.

    Args:
        text   : input string
        method : 'lemma'    → SpaCy lemmatization (default, best quality)
                 'porter'   → NLTK Porter Stemmer
                 'snowball' → NLTK Snowball Stemmer

    Returns:
        List of processed tokens
    """
    cleaned = clean_text(text)

    if method == "lemma" and SPACY_AVAILABLE:
        return lemmatize_spacy(cleaned)

    # NLTK pipeline for stemming
    tokens  = tokenize_nltk(cleaned)
    tokens  = remove_stopwords(tokens)

    if method == "porter":
        return stem_porter(tokens)
    elif method == "snowball":
        return stem_snowball(tokens)

    return tokens
