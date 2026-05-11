import os

from core.jd_parser.extract_jd_text import extract_text_from_pdf
from utils.text_cleaning import clean_jd_text
from core.jd_parser.jd_structurer import JDStructurer
from utils.json_utils import save_json


class JDParserPipeline:

    def __init__(self):
        self.structurer = JDStructurer()

    def run(self, pdf_path: str):

        # STEP 1: extract raw text
        raw_text = extract_text_from_pdf(pdf_path)

        # STEP 2: clean text
        cleaned_text = clean_jd_text(raw_text)

        # STEP 3: structure using LLM
        structured_output = self.structurer.structure_jd(
            cleaned_text
        )

        # STEP 4: generate output filename
        pdf_name = os.path.basename(pdf_path)
        json_name = pdf_name.replace(".pdf", ".json")

        output_path = os.path.join(
            "data",
            "parsed_jd",
            json_name
        )

        # STEP 5: save parsed JSON
        save_json(
            structured_output,
            output_path
        )

        print(f"\nParsed JD saved at: {output_path}")

        return structured_output