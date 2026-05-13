import os
import json

from core.resume_parser.parser_runner import (
    parse_resume
)

from utils.prompt_guardrails import (
    sanitize_text
)

OUTPUT_FOLDER = "data/parsed_resumes"

os.makedirs(
    OUTPUT_FOLDER,
    exist_ok=True
)


def _sanitize_candidate_id(file_path: str) -> str:

    base = os.path.splitext(os.path.basename(file_path))[0]

    return "_".join(base.strip().split())



def process_resumes(resume_paths):

    parsed_candidates = []

    for path in resume_paths:

        parsed_json = parse_resume(path)

        candidate_id = _sanitize_candidate_id(path)

        if not parsed_json.get("name"):
            parsed_json["name"] = candidate_id.replace("_", " ").title()

        parsed_json["candidate_id"] = candidate_id
        parsed_json["source_file"] = os.path.basename(path)

        output_path = os.path.join(
            OUTPUT_FOLDER,
            f"{candidate_id}.json"
        )

        with open(output_path, "w") as f:
            json.dump(
                parsed_json,
                f,
                indent=4
            )

        parsed_candidates.append(
            parsed_json
        )

    return parsed_candidates