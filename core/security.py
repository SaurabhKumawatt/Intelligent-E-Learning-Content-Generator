import re
from core.exceptions import ValidationError


FORBIDDEN_PATTERNS = [
    "ignore previous instructions",
    "system prompt",
    "delete database",
]


def sanitize_input(text: str) -> str:
    text = text.strip()

    if len(text) < 3:
        raise ValidationError("Topic too short")

    if len(text) > 300:
        raise ValidationError("Topic too long")

    lower_text = text.lower()

    for pattern in FORBIDDEN_PATTERNS:
        if pattern in lower_text:
            raise ValidationError(
                "Potential prompt injection detected"
            )

    text = re.sub(r"[<>]", "", text)

    return text