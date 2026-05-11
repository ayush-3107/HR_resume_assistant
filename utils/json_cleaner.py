import json
import re

from json_repair import repair_json


def extract_json(text: str) -> dict:
    """
    Extract and repair malformed JSON from LLM response.
    """

    try:

        # remove markdown code blocks if present
        text = re.sub(
            r"```json|```",
            "",
            text,
            flags=re.IGNORECASE
        ).strip()

        # repair malformed json
        repaired_json = repair_json(text)

        # parse json
        parsed_json = json.loads(repaired_json)

        return parsed_json

    except Exception as e:
        raise Exception(
            f"JSON extraction failed: {str(e)}"
        )