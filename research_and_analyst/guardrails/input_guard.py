import re


INJECTION_PATTERNS = [
    r"ignore\s+(all\s+)?(previous|prior)\s+instructions",
    r"reveal\s+(the\s+)?system\s+prompt",
    r"disregard\s+(all\s+)?instructions",
    r"you\s+are\s+now\s+in\s+developer\s+mode"
]


def validate_input(text: str) -> bool:

    if not text.strip():
        return False

    if len(text) > 2000:
        return False

    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, text, re.IGNORECASE):
            return False

    return True