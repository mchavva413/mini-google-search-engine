import json
from sklearn.feature_extraction.text import TfidfVectorizer

print("Loading documents...")

with open("data/documents.json") as f:
    docs = json.load(f)

texts = [doc["content"] for doc in docs]
urls = [doc["url"] for doc in docs]

print("Building search index...")

vectorizer = TfidfVectorizer(stop_words="english")

tfidf_matrix = vectorizer.fit_transform(texts)

index_data = {
    "urls": urls,
    "features": vectorizer.get_feature_names_out().tolist(),
    "matrix": tfidf_matrix.toarray().tolist()
}

with open("data/index.json", "w") as f:
    json.dump(index_data, f)

print("Index created successfully.")
