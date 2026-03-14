# 🚀 Mini Google – Distributed Search Engine

![Python](https://img.shields.io/badge/Python-3.9-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green)
![Status](https://img.shields.io/badge/Project-Working-success)

A **Mini Google Search Engine** built from scratch using Python and FastAPI.

This project demonstrates how real search engines work internally including:

- Web crawling
- Document indexing
- Search ranking
- Backend APIs
- Search UI

# ✨ Features

🔎 Web crawler to fetch website content  
📄 Document storage system  
⚡ Fast search API built with FastAPI  
🧠 Keyword ranking system  
📑 Search snippets generation  
🌙 Dark-mode Google-style UI  
💡 Autocomplete suggestions  


# 🧠 Search Engine Architecture
    User Query
        │
        ▼
   FastAPI API
        │
        ▼
    Search Index
        │
        ▼
   Documents Store
        │
        ▼
    Web Crawler


# 📂 Project Structure
mini-google-search-engine/
│
├── api/
│   └── search_api.py          # FastAPI backend handling search queries
│
├── crawler/
│   └── crawler.py             # Crawls webpages and collects content
│
├── indexer/
│   └── indexer.py             # Builds searchable index from documents
│
├── ui/
│   ├── index.html             # Search engine homepage
│   ├── style.css              # Dark-mode UI styling
│   └── script.js              # Search logic & autocomplete
│
├── data/
│   └── documents.json         # Stored crawled webpage data
│
├── screenshots/
│   └── search-ui.png          # Screenshot of the search UI
│
├── requirements.txt           # Python dependencies
└── README.md                  # Project documentation

🛠 Tech Stack
Layer	                       Technologies
Backend	                       Python.FastAPI
Frontend	               HTML · CSS · JavaScript
Data Processing	Web Crawling · Search Indexing

🚧 Future Improvements
Feature	Description
🔎 PageRank	Implement link-based ranking algorithm
🤖 Semantic Search	Use AI to understand meaning of queries
🧠 Vector Search	Use embeddings for better relevance
🌐 Distributed Crawling	Scale crawler across multiple workers
📊 Advanced Ranking	Improve ranking using TF-IDF


