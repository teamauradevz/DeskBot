COMPLEX_KEYWORDS = [
    "why", "how", "explain", "compare", "difference",
    "meaning", "theory", "reason", "example"
]

def is_complex_intent(text: str) -> bool:
    text = text.lower()

    if len(text.split()) > 6:
        return True

    for kw in COMPLEX_KEYWORDS:
        if kw in text:
            return True

    return False
