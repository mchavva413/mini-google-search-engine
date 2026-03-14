from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import json
import re

app = FastAPI()

app.mount("/ui", StaticFiles(directory="ui"), name="ui")

# Load documents
with open("data/documents.json") as f:
    documents = json.load(f)


@app.get("/")
def home():
    return FileResponse("ui/index.html")


# SEARCH API
@app.get("/search")
def search(q: str):

    query = q.lower()
    results = []

    for doc in documents:

        text = doc["content"].lower()
        words = re.findall(r'\b\w+\b', text)

        score = words.count(query)

        if score > 0:

            index = text.find(query)
            start = max(index - 80, 0)
            end = min(index + 160, len(text))

            snippet = doc["content"][start:end].replace("\n", " ")

            results.append({
                "url": doc["url"],
                "title": doc["url"],
                "snippet": snippet + "...",
                "score": score
            })

    results.sort(key=lambda x: x["score"], reverse=True)

    return {"results": results[:10]}


# AUTOCOMPLETE SUGGESTIONS
@app.get("/suggest")
def suggest(q: str):

    query = q.lower()

    suggestions = set()

    for doc in documents:

        text = doc["content"].lower()
        words = re.findall(r'\b\w+\b', text)

        for w in words:
            if w.startswith(query) and len(w) > 2:
                suggestions.add(w)

    return {"suggestions": list(suggestions)[:5]}
