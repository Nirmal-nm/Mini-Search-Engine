# 🔍 NLP Search Engine

A full Information Retrieval system built using **SpaCy**, **NLTK**, and **Regex** — implementing all core NLP and IR concepts from scratch.

> **Built by Nirmal Mewada** | B.Tech CSE, Sitare University  
> Course: Search Engines and Information Retrieval

---

## 🧠 NLP Concepts Used

| Concept | Tool | Description |
|---------|------|-------------|
| Tokenization | SpaCy + NLTK | Splits text into word tokens |
| Stop Word Removal | NLTK | Filters common words (is, the, and...) |
| Stemming (Porter) | NLTK | Reduces words to root — `running → run` |
| Stemming (Snowball) | NLTK | Improved Porter — more accurate |
| Lemmatization | SpaCy | Context-aware — `was → be`, `mice → mouse` |
| POS Tagging | NLTK | Noun/Verb/Adjective tagging |
| Regex Cleaning | Python `re` | Removes special chars and digits |

## 📐 IR Concepts Used

| Concept | Description |
|---------|-------------|
| Inverted Index | Maps each term → documents containing it |
| TF (Term Frequency) | How often term appears in a document |
| IDF (Inverse Doc Freq) | How rare a term is across all documents |
| TF-IDF Score | TF × IDF — higher = more relevant |
| Query Processing | Processes user query through full NLP pipeline |

---

## 📁 Project Structure

```
NLP-Search-Engine/
│
├── main.py                     ← Entry point (run this)
├── requirements.txt            ← Install dependencies
│
├── data/
│   └── corpus.py               ← Document collection
│
├── src/
│   ├── preprocessor.py         ← All NLP processing
│   ├── indexer.py              ← Inverted index builder
│   ├── ranker.py               ← TF-IDF scoring
│   └── query_processor.py      ← Query handler + NLP analysis
│
└── tests/
    └── test_nlp.py             ← Unit tests
```

---

## 🚀 Setup & Run

```bash
# 1. Clone the repo
git clone https://github.com/Nirmal-nm/NLP-Search-Engine.git
cd NLP-Search-Engine

# 2. Install dependencies
pip install -r requirements.txt
python -m spacy download en_core_web_sm

# 3. Run the search engine
python main.py
```

---

## 💡 Example Output

```
  Search (LEMMA): machine learning

  ══════════════════════════════════════
  Query   : 'machine learning'
  Tokens  : ['machine', 'learn']
  Method  : LEMMA | Found: 3 result(s)
  ══════════════════════════════════════

  [1] Score: 0.2749  |  Doc #6
      Deep learning is a subset of machine learning...

  [2] Score: 0.2499  |  Doc #2
      Machine learning algorithms help computers...
```

---

## 🔬 NLP Analysis Mode

```
  NLP Query Analysis for: "machines are learning fast"

  Original Query  : machines are learning fast
  After Regex     : machines are learning fast
  NLTK Tokens     : ['machines', 'are', 'learning', 'fast']
  Stop Words Out  : ['machines', 'learning', 'fast']
  POS Tags        : [('machines', 'NNS'), ('learning', 'VBG'), ('fast', 'RB')]
  Porter Stems    : ['machin', 'learn', 'fast']
  Snowball Stems  : ['machin', 'learn', 'fast']
  SpaCy Lemmas    : ['machine', 'learn', 'fast']
```

---

## 🛠️ Tech Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![SpaCy](https://img.shields.io/badge/SpaCy-09A3D5?style=flat&logo=spacy&logoColor=white)
![NLTK](https://img.shields.io/badge/NLTK-3776AB?style=flat&logo=python&logoColor=white)

---

## 📬 Connect

**Nirmal Mewada**  
📧 nirmalmewada220@gmail.com  
🔗 [LinkedIn](https://linkedin.com/in/nirmalmewada) | [GitHub](https://github.com/Nirmal-nm)
