import json
import os


def save_json(data: dict, output_path: str):
    """
    Save dictionary as formatted JSON.
    """

    try:
        os.makedirs(
            os.path.dirname(output_path),
            exist_ok=True
        )

        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(
                data,
                f,
                indent=4,
                ensure_ascii=False
            )

    except Exception as e:
        raise Exception(
            f"Failed to save JSON: {str(e)}"
        )