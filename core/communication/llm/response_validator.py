def is_poor_response(response: str, user_text: str) -> bool:
    if not response:
        return True

    if len(response.split()) < 5:
        return True

    user_keywords = set(user_text.lower().split())
    response_keywords = set(response.lower().split())

    overlap = user_keywords.intersection(response_keywords)

    if len(overlap) < 1:
        return True

    return False
