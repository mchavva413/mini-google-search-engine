import requests
from bs4 import BeautifulSoup
import json
import os
from urllib.parse import urljoin

# starting websites
start_urls = [
    "https://www.bbc.com",
    "https://www.cnn.com",
    "https://example.com"
]

visited = set()
to_visit = list(start_urls)

documents = []

MAX_PAGES = 40

while to_visit and len(visited) < MAX_PAGES:

    url = to_visit.pop(0)

    if url in visited:
        continue

    try:
        print("Crawling:", url)

        response = requests.get(url, timeout=5)

        soup = BeautifulSoup(response.text, "html.parser")

        text = soup.get_text()

        documents.append({
            "url": url,
            "content": text
        })

        visited.add(url)

        # find links on the page
        for link in soup.find_all("a", href=True):

            new_url = urljoin(url, link["href"])

            # ignore fragments and duplicates
            if (
                new_url.startswith("http")
                and "#" not in new_url
                and new_url not in visited
                and new_url not in to_visit
            ):
                to_visit.append(new_url)

    except Exception as e:
        print("Error crawling:", url)

# create data folder
os.makedirs("data", exist_ok=True)

# save crawled documents
with open("data/documents.json", "w") as f:
    json.dump(documents, f)

print("Crawling finished.")
print("Pages crawled:", len(documents))
