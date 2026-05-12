import os
import json

from core.embeddings.profile_builder import (
    build_candidate_profiles
)


INPUT_FOLDER = "data/parsed_resumes"
OUTPUT_FOLDER = "data/candidate_profiles"

os.makedirs(
    OUTPUT_FOLDER,
    exist_ok=True
)



def generate_profiles():

    for file in os.listdir(INPUT_FOLDER):

        if not file.endswith(".json"):
            continue

        input_path = os.path.join(
            INPUT_FOLDER,
            file
        )

        with open(input_path, "r") as f:
            candidate_data = json.load(f)

        profile = build_candidate_profiles(
            candidate_data
        )

        output_path = os.path.join(
            OUTPUT_FOLDER,
            file
        )

        with open(output_path, "w") as f:
            json.dump(profile, f, indent=4)