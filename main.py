import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import numpy as np

# Download required NLTK data (only needs to be done once)
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

# Sample news articles (replace with your actual data)
articles = [
    "Scientists discover new evidence of water on Mars, raising hopes for potential life.",
    "New study reveals the impact of climate change on polar bear populations.",
    "The stock market experienced a significant surge after positive economic data was released.",
    "Political tensions rise as negotiations between countries stall.",
    "Breakthrough in renewable energy technology promises cheaper solar power.",
    "Polar bear populations are declining due to melting ice caps, according to recent research.",
    "Mars exploration continues with the deployment of a new rover.",
    "Economic growth fuels optimism in the financial sector.",
    "Diplomatic efforts to resolve the international conflict are ongoing.",
    "Solar energy becomes more accessible with innovative new panels."
]

# Preprocessing
stop_words = set(stopwords.words('english'))

def preprocess(text):
    text = text.lower()
    tokens = word_tokenize(text)
    tokens = [w for w in tokens if not w in stop_words and w.isalnum()]
    return " ".join(tokens)

processed_articles = [preprocess(article) for article in articles]

# Feature Extraction
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(processed_articles)

# Clustering
num_clusters = 3  # Adjust as needed
kmeans = KMeans(n_clusters=num_clusters, n_init=10, random_state=42)
kmeans.fit(X)
clusters = kmeans.labels_

# Output
print("Clustering Results:")
for i in range(num_clusters):
    print(f"\nCluster {i + 1}:")
    for j, cluster_label in enumerate(clusters):
        if cluster_label == i:
            print(f"- {articles[j]}")

# Cluster Summarization (basic - can be improved)
print("\nCluster Summaries:")
for i in range(num_clusters):
    cluster_indices = [j for j, cluster_label in enumerate(clusters) if cluster_label == i]
    cluster_texts = [articles[j] for j in cluster_indices]
    if cluster_texts:
        print(f"Cluster {i+1} Summary: {cluster_texts[0][:50]}...") # First 50 characters of first article
    else:
        print(f"Cluster {i+1} Summary: No articles in this cluster.")