from difflib import SequenceMatcher

HUB_KEYWORDS = {
    "science", "mathematics", "technology",
    "history", "philosophy", "engineering"
}

def similarity(a: str, b: str) -> float:
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()

def score_link(title: str, target: str, depth: int) -> float:
    score = similarity(title, target)

    # hub bias
    if any(word in title.lower() for word in HUB_KEYWORDS):
        score += 0.1

    # depth penalty (prefer shorter paths)
    score -= depth * 0.05

    return score
