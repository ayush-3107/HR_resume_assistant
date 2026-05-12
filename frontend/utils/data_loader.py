import os
import json


SCORES_FOLDER = "data/scores"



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

            if email:
                display_label = f"{candidate_name} ({email}) [{candidate_id}]"
            else:
                display_label = f"{candidate_name} [{candidate_id}]"

            candidate_record = {
                "candidate_id": candidate_id,
                "candidate_name": candidate_name,
                "email": email,
                "final_score": data.get("final_score", 0),
                "display_label": display_label
            }

            dedupe_key = email.lower() if email else candidate_id

            existing = candidates_by_key.get(dedupe_key)

            if existing is None or candidate_record["final_score"] > existing["final_score"]:
                candidates_by_key[dedupe_key] = candidate_record

    return list(candidates_by_key.values())