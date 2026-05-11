import re

COLLEGE_KEYWORDS = [
    "University",
    "Institute",
    "College",
    "NIT",
    "IIT",
    "School"
]

def extract_college(education_text):

    lines = education_text.split("\n")

    for line in lines:

        for keyword in COLLEGE_KEYWORDS:

            if keyword.lower() in line.lower():
                return line.strip()

    return None

def extract_education(text: str):

    education_data = {
        "degree": None,
        "college": None,
        "cgpa": None
    }

    degree_patterns = [
        r"Bachelor of Technology",
        r"B\.Tech",
        r"Bachelor of Engineering",
        r"B\.E",
        r"Master of Technology",
        r"M\.Tech"
    ]

    for pattern in degree_patterns:
        match = re.search(pattern, text, re.IGNORECASE)

        if match:
            education_data["degree"] = match.group()
            break

    cgpa_match = re.search(
        r"CGPA[: ]+([\d.]+)",
        text,
        re.IGNORECASE
    )

    if cgpa_match:
        education_data["cgpa"] = cgpa_match.group(1)

    education_data["college"] = extract_college(text)

    return education_data