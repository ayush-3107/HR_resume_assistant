import re

SECTION_HEADERS = [
    "Education",
    "Technical Skills",
    "Experience",
    "Projects",
    "Achievements",
    "Volunteer"
]

def split_sections(text):

    lines = text.split("\n")

    sections = {}

    current_section = "header"

    sections[current_section] = []

    for line in lines:

        clean_line = line.strip()

        if clean_line in SECTION_HEADERS:
            current_section = clean_line.lower()
            sections[current_section] = []
        else:
            sections[current_section].append(clean_line)

    for key in sections:
        sections[key] = "\n".join(sections[key])

    return sections