import os
import json

from core.embeddings.profile_builder import (
    build_candidate_profiles
)

INPUT_FOLDER = "data/parsed_resumes"

OUTPUT_FOLDER = (
    "data/candidate_profiles"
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


def process_profiles():

    files = os.listdir(
        INPUT_FOLDER
    )

    for file in files:

        if not file.endswith(".json"):
            continue

        input_path = os.path.join(
            INPUT_FOLDER,
            file
        )

        candidate_data = load_json(
            input_path
        )

        profile = build_candidate_profiles(
            candidate_data
        )

        output_path = os.path.join(
            OUTPUT_FOLDER,
            file
        )

        save_json(profile, output_path)

        print(f"Saved profile: {file}")


if __name__ == "__main__":

    process_profiles()