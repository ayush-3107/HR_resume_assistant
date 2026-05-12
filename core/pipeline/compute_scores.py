import os
import json

from core.embeddings.candidate_matcher import (
    compare_candidate_to_jd
)


JD_FOLDER = "data/parsed_jd"
RESUME_FOLDER = "data/parsed_resumes"
SCORES_FOLDER = "data/scores"

os.makedirs(
    SCORES_FOLDER,
    exist_ok=True
)



def compute_all_scores():

    jd_path = os.path.join(
        JD_FOLDER,
        "parsed_jd.json"
    )

    with open(jd_path, "r") as f:
        jd_data = json.load(f)


    for file in os.listdir(
        RESUME_FOLDER
    ):

        if not file.endswith(".json"):
            continue

        resume_path = os.path.join(
            RESUME_FOLDER,
            file
        )

        with open(resume_path, "r") as f:
            candidate_data = json.load(f)

        result = compare_candidate_to_jd(
            jd_data,
            candidate_data
        )

        candidate_id = candidate_data.get(
            "candidate_id",
            os.path.splitext(file)[0]
        )

        inferred_source_file = candidate_data.get("source_file", "")

        if not inferred_source_file:
            base = os.path.splitext(file)[0]

            pdf_candidate = f"{base}.pdf"
            docx_candidate = f"{base}.docx"

            if os.path.exists(os.path.join("data/uploaded_resumes", pdf_candidate)):
                inferred_source_file = pdf_candidate
            elif os.path.exists(os.path.join("data/uploaded_resumes", docx_candidate)):
                inferred_source_file = docx_candidate

        result["candidate_id"] = candidate_id
        result["source_file"] = inferred_source_file

        if not result.get("candidate_name"):
            result["candidate_name"] = candidate_id.replace("_", " ").title()

        result["email"] = candidate_data.get(
            "email",
            ""
        )

        result["phone"] = candidate_data.get(
            "phone",
            ""
        )

        result["skills_score"] = round(
            result["skills_similarity"] * 10,
            2
        )

        result["experience_score"] = round(
            result[
                "experience_similarity"
            ] * 10,
            2
        )

        result["education_score"] = round(
            result[
                "education_similarity"
            ] * 10,
            2
        )

        result["projects_score"] = round(
            result[
                "projects_similarity"
            ] * 10,
            2
        )

        result["communication_score"] = round(
            result[
                "communication_similarity"
            ] * 10,
            2
        )

        output_path = os.path.join(
            SCORES_FOLDER,
            file
        )

        with open(output_path, "w") as f:
            json.dump(result, f, indent=4)