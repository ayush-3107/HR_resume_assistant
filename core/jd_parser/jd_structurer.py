from core.llm.gemini_client import GeminiClient
from core.llm.retry_handler import retry_llm_call
from tenacity import RetryError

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

        # call llm with retry — if it ultimately fails, fall back to a safe heuristic
        try:
            raw_response = retry_llm_call(
                self.llm.generate,
                prompt
            )
        except Exception as e:
            # Catch tenacity.RetryError or any unexpected exception from the LLM client
            print(f"LLM call raised an exception: {e}")
            raw_response = None

        # If retry helper returned None (failed), fall back
        if raw_response is None:
            print("LLM retry failed; falling back to heuristic JD parsing.")
            # fall-through to fallback logic below
        else:
            try:
                # robust json extraction
                parsed_json = extract_json(raw_response)

                # validate schema
                validated_output = JDStructuredOutput(**parsed_json)
                return validated_output.model_dump()
            except Exception as e:
                print("\n========= RAW LLM RESPONSE =========\n")
                print(raw_response)
                raise Exception(f"Failed to parse LLM JSON output: {str(e)}")

        # Fallback path (LLM unavailable or returned unparsable output)
        # LLM exhausted retries (rate limits, quota, etc.) — fallback to simple parsing
        role_title = None
        raw_summary = None
        try:
            # derive a simple title from the first non-empty line
            for line in cleaned_text.splitlines():
                if line.strip():
                    role_title = line.strip()
                    break
            raw_summary = cleaned_text.strip()[:1000]
        except Exception:
            role_title = None
            raw_summary = cleaned_text[:1000] if cleaned_text else None

        fallback = {
            "role_title": role_title,
            "skills_match": {
                "required_skills": [],
                "preferred_skills": [],
                "tools_and_technologies": []
            },
            "experience_relevance": {
                "minimum_years": None,
                "responsibilities": [],
                "domain_experience": []
            },
            "education_and_certs": {
                "degrees": [],
                "branches": [],
                "certifications": [],
                "academic_requirements": []
            },
            "communication_quality": [],
            "raw_summary": raw_summary,
        }

        validated_output = JDStructuredOutput(**fallback)
        return validated_output.model_dump()


def build_jd_json(cleaned_text: str):

    """Backward-compatible wrapper used by the pipeline import path."""

    return JDStructurer().structure_jd(cleaned_text)