import re


ROLE_KEYWORDS = [
    "Intern",
    "Engineer",
    "Developer",
    "Analyst",
    "Researcher"
]

def extract_experience(experience_text):

    lines = [
        line.strip()
        for line in experience_text.split("\n")
        if line.strip()
    ]

    experiences = []

    current_exp = {}

    for line in lines:

        # company line
        if (
            any(char.isalpha() for char in line)
            and "(" in line
        ):
            current_exp["company"] = line

        # role line
        elif any(role in line for role in ROLE_KEYWORDS):

            current_exp["role"] = line

            experiences.append(current_exp)

            current_exp = {}

    return experiences