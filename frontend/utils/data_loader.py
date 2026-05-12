import os
import json

from pathlib import Path


SCORES_FOLDER = "data/scores"
PARSED_RESUMES_FOLDER = Path("data/parsed_resumes")



def load_candidate_scores():

    candidates_by_key = {}

    if not os.path.exists(SCORES_FOLDER):
        return []

    for file in os.listdir(SCORES_FOLDER):

        if file.endswith(".json"):

            path = os.path.join(
                SCORES_FOLDER,
                file
            )

            with open(path, "r") as f:
                data = json.load(f)

            candidate_id = data.get(
                "candidate_id",
                os.path.splitext(file)[0]
            )

            candidate_name = data.get(
                "candidate_name",
                candidate_id.replace("_", " ").title()
            )

            email = data.get("email", "")
            phone = data.get("phone", "")

            if not phone:
                parsed_resume_path = PARSED_RESUMES_FOLDER / f"{candidate_id}.json"
                if parsed_resume_path.exists():
                    try:
                        with open(parsed_resume_path, "r", encoding="utf-8") as parsed_file:
                            parsed_resume = json.load(parsed_file)
                        phone = parsed_resume.get("phone", "")
                    except Exception:
                        phone = ""

            if email:
                display_label = f"{candidate_name} ({email}) [{candidate_id}]"
            else:
                display_label = f"{candidate_name} [{candidate_id}]"

            candidate_record = {
                "candidate_id": candidate_id,
                "candidate_name": candidate_name,
                "email": email,
                "phone": phone,
                "final_score": data.get("final_score", 0),
                "skills_score": data.get("skills_score", 0),
                "experience_score": data.get("experience_score", 0),
                "education_score": data.get("education_score", 0),
                "projects_score": data.get("projects_score", 0),
                "communication_score": data.get("communication_score", 0),
                "display_label": display_label
            }

            dedupe_key = email.lower() if email else candidate_id

            existing = candidates_by_key.get(dedupe_key)

            if existing is None or candidate_record["final_score"] > existing["final_score"]:
                candidates_by_key[dedupe_key] = candidate_record

    return list(candidates_by_key.values())