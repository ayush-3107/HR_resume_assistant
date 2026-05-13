import re


BLOCKED_PATTERNS = [

    r"ignore previous instructions",

    r"system prompt",

    r"act as",

    r"override",

    r"bypass"

]


def sanitize_text(text):

    for pattern in BLOCKED_PATTERNS:

        text = re.sub(
            pattern,
            "[BLOCKED]",
            text,
            flags=re.IGNORECASE
        )

    return text