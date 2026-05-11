import re


def clean_jd_text(text: str) -> str:
    """
    Cleans extracted JD text before sending to LLM.
    """

    # remove excessive whitespace
    text = re.sub(r"\s+", " ", text)

    # remove suspicious prompt injection patterns
    blocked_patterns = [
        r"ignore previous instructions",
        r"system prompt",
        r"act as",
        r"jailbreak",
        r"developer mode",
        r"disregard instructions",
    ]

    for pattern in blocked_patterns:
        text = re.sub(pattern, "", text, flags=re.IGNORECASE)

    return text.strip()