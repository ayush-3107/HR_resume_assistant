import re

from core.resume_parser.skill_extractor import extract_skills
from core.resume_parser.education_extractor import extract_education
from core.resume_parser.experience_extractor import extract_experience
from core.resume_parser.project_extractor import extract_projects


def extract_name(text):

    lines = text.split("\n")

    for line in lines[:10]:

        line = line.strip()

        if (
            len(line.split()) >= 2
            and "@" not in line
            and not any(char.isdigit() for char in line)
            and len(line) < 40
        ):
            return line

    return None



def extract_email(text: str):

    match = re.search(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    return match.group() if match else None



def extract_phone(text: str):

    match = re.search(
        r"\+?\d[\d\s\-]{8,}",
        text
    )

    return match.group().strip() if match else None


def build_candidate_json(text: str):

    return {
        "name": extract_name(text),
        "email": extract_email(text),
        "phone": extract_phone(text),
        "skills": extract_skills(text),
        "education": extract_education(text),
        "experience": extract_experience(text),
        "projects": extract_projects(text)
    }