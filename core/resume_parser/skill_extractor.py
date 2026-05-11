import re


SKILLS_DB = [
    "Python",
    "C",
    "C++",
    "Java",
    "FastAPI",
    "Flask",
    "Django",
    "React",
    "ReactJS",
    "NodeJS",
    "MongoDB",
    "MySQL",
    "PostgreSQL",
    "Docker",
    "Kubernetes",
    "AWS",
    "FAISS",
    "NLP",
    "Machine Learning",
    "Deep Learning",
    "TensorFlow",
    "PyTorch",
    "Git",
    "GitHub",
    "Streamlit",
    "Pandas",
    "NumPy",
    "Scikit-learn",
    "OpenCV",
    "LangChain",
    "Gemini API",
    "REST API"
]


def extract_skills(text: str):

    found_skills = set()

    for skill in SKILLS_DB:

        if re.search(rf"\b{re.escape(skill)}\b", text, re.IGNORECASE):
            found_skills.add(skill)

    return sorted(found_skills)