import re

def extract_named_entities(text: str) -> dict:
    # Simple entity mock: find capitalized words
    entities = re.findall(r'\b[A-Z][a-z]+\b', text)
    return {"entities": list(set(entities))}
