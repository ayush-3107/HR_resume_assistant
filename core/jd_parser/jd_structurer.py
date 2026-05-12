from core.llm.gemini_client import GeminiClient
from core.llm.retry_handler import retry_llm_call

from core.jd_parser.jd_prompt import JD_EXTRACTION_PROMPT
from core.jd_parser.jd_schema import JDStructuredOutput

from utils.json_cleaner import extract_json


class JDStructurer:

    def __init__(self):
        self.llm = GeminiClient()

    def structure_jd(self, cleaned_text: str):

        prompt = JD_EXTRACTION_PROMPT.format(
            jd_text=cleaned_text
        )

        # call llm
        raw_response = retry_llm_call(
            self.llm.generate,
            prompt
        )

        try:

            # robust json extraction
            parsed_json = extract_json(
                raw_response
            )

            # validate schema
            validated_output = JDStructuredOutput(
                **parsed_json
            )

            return validated_output.model_dump()

        except Exception as e:

            print("\n========= RAW LLM RESPONSE =========\n")
            print(raw_response)

            raise Exception(
                f"Failed to parse LLM JSON output: {str(e)}"
            )


def build_jd_json(cleaned_text: str):

    """Backward-compatible wrapper used by the pipeline import path."""

    return JDStructurer().structure_jd(cleaned_text)