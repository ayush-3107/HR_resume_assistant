import re


def clean_resume_text(text):

    text = text.replace("•", "\n• ")
    text = text.replace("▪", "\n▪ ")
    text = text.replace("●", "\n● ")

    # remove excessive spaces
    text = re.sub(r"[ \t]+", " ", text)

    # normalize newlines
    text = re.sub(r"\n+", "\n", text)

    return text.strip()