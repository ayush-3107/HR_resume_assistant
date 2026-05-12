import os
import json

from core.embeddings.embedding_generator import (
    generate_embedding
)


PROFILE_FOLDER = "data/candidate_profiles"
OUTPUT_FOLDER = "data/embeddings"

os.makedirs(
    OUTPUT_FOLDER,
    exist_ok=True
)



def generate_all_embeddings():

    for file in os.listdir(PROFILE_FOLDER):

        if not file.endswith(".json"):
            continue

        path = os.path.join(
            PROFILE_FOLDER,
            file
        )

        with open(path, "r") as f:
            profile = json.load(f)

        embeddings = {
            "candidate_name": profile[
                "candidate_name"
            ],

            "skills_embedding": generate_embedding(
                profile["skills_profile"]
            ).tolist(),

            "experience_embedding": generate_embedding(
                profile[
                    "experience_profile"
                ]).tolist(),

            "projects_embedding": generate_embedding(
                profile[
                    "projects_profile"
                ]).tolist()
        }

        output_path = os.path.join(
            OUTPUT_FOLDER,
            file
        )

        with open(output_path, "w") as f:
            json.dump(
                embeddings,
                f,
                indent=4
            )