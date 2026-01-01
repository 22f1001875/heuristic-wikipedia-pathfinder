from collections import deque
from fetch_page import fetch_article
from extract_links import extract_links
from scorer import score_link
def find_path(start: str, target: str, max_depth: int = 4):
    """
    Finds a path from start to target using BFS.
    Returns the path if found, else None.
    """
    from collections import deque

    queue = deque([[start]])
    visited = {start}

    while queue:
        path = queue.popleft()
        current = path[-1]

        if current == target:
            return path

        if len(path) > max_depth + 1:
            continue

        soup = fetch_article(current)
        links = extract_links(soup)

        for link in links:
            if link in visited:
                continue

            visited.add(link)
            queue.append(path + [link])

    return None


def bfs_paths(start: str, max_depth: int = 2):
    """
    Performs BFS traversal from a start page,
    yielding paths without revisiting pages.
    """
    queue = deque([[start]])
    visited = {start}

    while queue:
        path = queue.popleft()
        current = path[-1]

        if len(path) > max_depth + 1:
            continue

        soup = fetch_article(current)
        links = extract_links(soup)
        links = sorted(
		links,
		key=lambda link:score_link(link, target, len(path)),
		reverse=True
	)

        for link in links:
            if link in visited:
                continue

            visited.add(link)
            new_path = path + [link]
            queue.append(new_path)

            yield new_path
if __name__ == "__main__":
    path = find_path(
        start="Graph theory",
        target="Mathematics",
        max_depth=2
    )
    print(path)

