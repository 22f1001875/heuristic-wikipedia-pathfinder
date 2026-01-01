import requests
from bs4 import BeautifulSoup

WIKI_BASE = "https://en.wikipedia.org"

HEADERS = {
    "User-Agent": (
        "WikipediaGraphNavigator/1.0 "
        "(learning project; contact: george@example.com)"
    )
}

def fetch_article(title: str) -> BeautifulSoup:
    """
    Fetches a Wikipedia article and returns a parsed BeautifulSoup object.
    Respects Wikipedia's User-Agent policy.
    """
    url = f"{WIKI_BASE}/wiki/{title.replace(' ', '_')}"
    response = requests.get(url, headers=HEADERS, timeout=10)
    response.raise_for_status()
    return BeautifulSoup(response.text, "html.parser")
if __name__ == "__main__":
    soup = fetch_article("Graph theory")
    print(soup.title.text)
