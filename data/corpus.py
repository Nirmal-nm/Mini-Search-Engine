# data/corpus.py
# Large Document Corpus - 50 Diverse Topics
# Built for NLP Search Engine by Nirmal Mewada

documents = {
    # ── Technology & Programming ──────────────────────────
    1:  "Python is a powerful and versatile programming language widely used in machine learning, web development, and data science.",
    2:  "Machine learning algorithms help computers learn patterns from data without being explicitly programmed by humans.",
    3:  "Deep learning uses neural networks with many layers to solve complex problems like image recognition and speech processing.",
    4:  "Web development involves building websites and web applications using HTML, CSS, JavaScript, and backend frameworks.",
    5:  "Python Flask and Django are popular web frameworks used to build REST APIs and full stack web applications.",
    6:  "Artificial intelligence enables machines to perform tasks that typically require human intelligence and reasoning.",
    7:  "Data science combines statistics, programming, and domain knowledge to extract meaningful insights from large datasets.",
    8:  "Natural language processing helps computers understand, interpret, and generate human language using NLP techniques.",
    9:  "SpaCy is a fast and modern NLP library used for tokenization, POS tagging, lemmatization, and named entity recognition.",
    10: "NLTK provides comprehensive tools for stemming, lemmatization, stopword removal, and text classification tasks in Python.",

    # ── Information Retrieval & Search ────────────────────
    11: "Information retrieval is the science of searching for documents, information, or metadata in large collections.",
    12: "Search engines use web crawling, indexing, and ranking algorithms to retrieve the most relevant results for a query.",
    13: "TF-IDF stands for Term Frequency Inverse Document Frequency and is used to rank document relevance in search engines.",
    14: "An inverted index maps each term to the list of documents containing it, enabling fast and efficient text search.",
    15: "Google uses PageRank algorithm combined with hundreds of other signals to rank web pages in search results.",

    # ── NLP Concepts ──────────────────────────────────────
    16: "Tokenization is the process of splitting text into individual words or sentences called tokens for NLP processing.",
    17: "Stemming reduces words to their root form by removing suffixes. For example, running becomes run using Porter Stemmer.",
    18: "Lemmatization converts words to their base dictionary form considering context. Was becomes be and mice becomes mouse.",
    19: "Stop words are common words like is, the, and, a that are filtered out before text processing in NLP pipelines.",
    20: "Regular expressions allow pattern matching in text using special syntax supported by the Python re module.",
    21: "Part of speech tagging labels each word as noun, verb, adjective, adverb, or other grammatical categories.",
    22: "Named entity recognition identifies and classifies entities like person names, organizations, and locations in text.",
    23: "Sentiment analysis determines whether a piece of text expresses positive, negative, or neutral sentiment.",
    24: "Text classification assigns predefined categories to text documents using supervised machine learning algorithms.",
    25: "Word embeddings like Word2Vec represent words as dense numerical vectors capturing semantic meaning and relationships.",

    # ── Sports ────────────────────────────────────────────
    26: "Cricket is a bat and ball sport played between two teams of eleven players on a circular field with a rectangular pitch.",
    27: "Virat Kohli is one of the greatest cricket batsmen of all time and has scored thousands of international runs for India.",
    28: "Football is the world's most popular sport played by over 250 million players in more than 200 countries worldwide.",
    29: "The Indian Premier League is a professional Twenty20 cricket league held every year in India with franchise teams.",
    30: "Chess is a two player strategy board game played on an eight by eight grid with sixteen pieces for each player.",

    # ── Food & Nutrition ──────────────────────────────────
    31: "Nutrition science studies how food and drink affect health. A balanced diet includes proteins, carbohydrates, fats, and vitamins.",
    32: "Indian cuisine is known for its rich spices, diverse flavors, and regional variety including dishes like biryani and curry.",
    33: "Proteins are essential macronutrients that help build and repair body tissues, muscles, enzymes, and hormones.",
    34: "Vegetables and fruits are rich in vitamins, minerals, and antioxidants that help protect the body from diseases.",
    35: "Coffee is one of the most consumed beverages in the world and contains caffeine which stimulates the nervous system.",

    # ── Science & Environment ─────────────────────────────
    36: "Climate change refers to long term shifts in global temperatures and weather patterns caused mainly by human activities.",
    37: "Solar energy is a renewable energy source that converts sunlight into electricity using photovoltaic solar panels.",
    38: "The human brain is the most complex organ in the body containing approximately 86 billion neurons connected by synapses.",
    39: "DNA deoxyribonucleic acid carries the genetic instructions for the development and functioning of all living organisms.",
    40: "Space exploration involves sending spacecraft and astronauts beyond Earth to study planets, moons, and the universe.",

    # ── Health & Medicine ─────────────────────────────────
    41: "Exercise and physical activity improve cardiovascular health, strengthen muscles, and reduce the risk of chronic diseases.",
    42: "Mental health includes emotional, psychological, and social well being and affects how people think, feel, and behave.",
    43: "Vaccines help the immune system recognize and fight specific viruses and bacteria to prevent infectious diseases.",
    44: "Yoga is an ancient Indian practice combining physical postures, breathing exercises, and meditation for overall wellness.",
    45: "Sleep is essential for physical and mental health. Adults need seven to nine hours of quality sleep every night.",

    # ── Business & Economy ────────────────────────────────
    46: "Entrepreneurship involves starting and running a new business venture to solve problems and generate value in the market.",
    47: "Stock markets allow companies to raise capital by selling shares to investors who can trade them on exchanges.",
    48: "Startups are early stage companies that aim to develop a scalable business model and disrupt existing markets.",
    49: "Digital marketing uses internet and online channels like social media, email, and search engines to reach customers.",
    50: "Blockchain is a decentralized distributed ledger technology that records transactions securely across multiple computers.",
}
