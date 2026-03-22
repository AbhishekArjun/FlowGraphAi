def validate_question(q: str) -> bool:
    """
    Check if the query is business/dataset related.
    """
    allowed_keywords = ["order", "invoice", "delivery", "payment", "customer", "product"]
    
    # Simple check: restrict questions without any domain keyword.
    if not any(word in q.lower() for word in allowed_keywords):
        return False

    blocked_keywords = ["movie", "song", "who is", "weather", "actor"]
    if any(word in q.lower() for word in blocked_keywords):
        return False
        
    return True
