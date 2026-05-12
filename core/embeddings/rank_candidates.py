import os
import json

from core.embeddings.candidate_matcher import (
    compare_candidate_to_jd
)

JD_FOLDER = "data/parsed_jd"
RESUME_FOLDER = "data/parsed_resumes"


def load_json(path):

    with open(path, "r") as f:
        return json.load(f)


def rank_all_candidates():

    jd_files = os.listdir(JD_FOLDER)

    jd_files = [f for f in jd_files if f.endswith(".json")]

    if not jd_files:
        raise Exception(
            "No JD JSON files found in data/parsed_jd"
        )

    jd_path = os.path.join(
        JD_FOLDER,
        jd_files[0]
    )

    jd_data = load_json(jd_path)

    candidate_scores = []

    for file in os.listdir(
        RESUME_FOLDER
    ):

        if not file.endswith(".json"):
            continue

        resume_path = os.path.join(
            RESUME_FOLDER,
            file
        )

        candidate_data = load_json(
            resume_path
        )

        result = compare_candidate_to_jd(
            jd_data,
            candidate_data
        )

        candidate_scores.append(
            result
        )

    ranked_candidates = sorted(
        candidate_scores,
        key=lambda x: x["final_score"],
        reverse=True
    )

    return ranked_candidates


if __name__ == "__main__":

    ranked = rank_all_candidates()

    for idx, candidate in enumerate(
        ranked,
        start=1
    ):

        print(
            f"""
Rank #{idx}

Candidate:
{candidate['candidate_name']}

Final Score:
{candidate['final_score']}

Skills Similarity:
{candidate['skills_similarity']}

Experience Similarity:
{candidate['experience_similarity']}

Projects Similarity:
{candidate['projects_similarity']}
"""
        )