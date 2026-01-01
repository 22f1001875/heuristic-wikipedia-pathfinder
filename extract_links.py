from bs4 import BeautifulSoup

def extract_links(soup: BeautifulSoup) -> list[str]:
    """
    Extracts valid outgoing Wikipedia article links
    from the article body.
    """
    content = soup.select_one("#mw-content-text")
    if not content:
        return []

    links = set()

    for a in content.find_all("a", href=True):
        href = a["href"]

        if not href.startswith("/wiki/"):
            continue
        if ":" in href:
            continue
        if "#" in href:
            continue

        title = href.replace("/wiki/", "").replace("_", " ")
        links.add(title)

    return sorted(links)
