import json
import os

from datetime import datetime


AUDIT_FILE = "data/audit_logs.json"


def log_human_override(data):

    os.makedirs("data", exist_ok=True)

    data["timestamp"] = str(
        datetime.now()
    )

    if not os.path.exists(AUDIT_FILE):

        with open(AUDIT_FILE, "w") as f:
            json.dump([], f)

    with open(AUDIT_FILE, "r") as f:
        logs = json.load(f)

    logs.append(data)

    with open(AUDIT_FILE, "w") as f:
        json.dump(
            logs,
            f,
            indent=4
        )