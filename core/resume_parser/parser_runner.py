import os
import json

from core.resume_parser.extract_resume_text import (
    extract_text_from_pdf,
    extract_text_from_docx
)

from core.resume_parser.resume_cleaner import clean_resume_text

from core.resume_parser.candidate_structurer import (
    build_candidate_json
)

from utils.prompt_guardrails import (
    sanitize_text
)


INPUT_FOLDER = "data/uploaded_resumes"
OUTPUT_FOLDER = "data/parsed_resumes"


os.makedirs(OUTPUT_FOLDER, exist_ok=True)



def parse_resume(file_path: str):

    if file_path.endswith(".pdf"):
        text = extract_text_from_pdf(file_path)

    elif file_path.endswith(".docx"):
        text = extract_text_from_docx(file_path)

    else:
        raise ValueError("Unsupported file format")
    # Guardrail implemented for preventing prompt injection 
    text = sanitize_text(text)
    cleaned_text = clean_resume_text(text)

    candidate_json = build_candidate_json(cleaned_text)

    return candidate_json


def save_json(data, output_path):

    with open(output_path, "w") as f:
        json.dump(data, f, indent=4)


def process_all_resumes():

    files = os.listdir(INPUT_FOLDER)

    for file in files:

        if not file.lower().endswith((".pdf", ".docx")):
            continue

        file_path = os.path.join(INPUT_FOLDER, file)

        try:
            parsed_data = parse_resume(file_path)

            output_file = os.path.join(
                OUTPUT_FOLDER,
                file.rsplit(".", 1)[0] + ".json"
            )

            save_json(parsed_data, output_file)

            print(f"Parsed: {file}")

        except Exception as e:
            print(f"Error processing {file}: {e}")


    print("Resume parsing complete")


if __name__ == "__main__":
    process_all_resumes()