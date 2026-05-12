import os
import json

from core.embeddings.embedding_generator import (
    generate_embedding
)

PROFILE_FOLDER = (
    "data/candidate_profiles"
)

OUTPUT_FOLDER = (
    "data/embeddings"
)

os.makedirs(
    OUTPUT_FOLDER,
    exist_ok=True
)


def load_json(path):

    with open(path, "r") as f:
        return json.load(f)


def save_json(data, path):

    with open(path, "w") as f:
        json.dump(
            data,
            f,
            indent=4
        )


def process_embeddings():

    files = os.listdir(
        PROFILE_FOLDER
    )

    for file in files:

        if not file.endswith(".json"):
            continue

        profile_path = os.path.join(
            PROFILE_FOLDER,
            file
        )

        profile_data = load_json(
            profile_path
        )

        skills_embedding = generate_embedding(
            profile_data[
                "skills_profile"
            ]
        ).tolist()

        experience_embedding = generate_embedding(
            profile_data[
                "experience_profile"
            ]
        ).tolist()

        projects_embedding = generate_embedding(
            profile_data[
                "projects_profile"
            ]
        ).tolist()

        embedding_json = {

            "candidate_name":
            profile_data[
                "candidate_name"
            ],

            "skills_embedding":
            skills_embedding,

            "experience_embedding":
            experience_embedding,

            "projects_embedding":
            projects_embedding
        }

        output_path = os.path.join(
            OUTPUT_FOLDER,
            file
        )

        save_json(
            embedding_json,
            output_path
        )

        print(
            f"Saved embeddings: {file}"
        )


if __name__ == "__main__":

    process_embeddings()