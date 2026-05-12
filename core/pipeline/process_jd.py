import json
import os

from core.jd_parser.jd_structurer import (
    build_jd_json
)

from core.jd_parser.extract_jd_text import (
    extract_text_from_pdf,
    extract_text_from_docx
)


OUTPUT_FOLDER = "data/parsed_jd"

os.makedirs(
    OUTPUT_FOLDER,
    exist_ok=True
)



def process_jd(jd_file_path):

    if jd_file_path.endswith(".pdf"):
        text = extract_text_from_pdf(jd_file_path)

    elif jd_file_path.endswith(".docx"):
        text = extract_text_from_docx(jd_file_path)

    else:
        with open(jd_file_path, "r") as f:
            text = f.read()

    jd_json = build_jd_json(text)

    output_path = os.path.join(
        OUTPUT_FOLDER,
        "parsed_jd.json"
    )

    with open(output_path, "w") as f:
        json.dump(jd_json, f, indent=4)

    return jd_json