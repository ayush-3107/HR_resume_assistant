import os
import json

from core.embeddings.profile_builder import build_candidate_profiles

RESUME_FOLDER = "data/parsed_resumes"
PROFILE_FOLDER = "data/candidate_profiles"

os.makedirs(PROFILE_FOLDER, exist_ok=True)


def load_json(path):
    with open(path, "r") as f:
        return json.load(f)


def save_json(data, path):
    with open(path, "w") as f:
        json.dump(data, f, indent=4)


def build_profiles():
    files = os.listdir(RESUME_FOLDER)

    for file in files:
        if not file.endswith(".json"):
            continue

        resume_path = os.path.join(RESUME_FOLDER, file)
        candidate_data = load_json(resume_path)

        profile = build_candidate_profiles(candidate_data)

        output_path = os.path.join(PROFILE_FOLDER, file)
        save_json(profile, output_path)

        print(f"Built profile: {file}")


if __name__ == "__main__":
    build_profiles()
    print("Profile building complete")
