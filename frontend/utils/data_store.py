"""
frontend/utils/data_store.py

Central data store for candidate records.
Scores are persisted to data/scores.json so edits survive reruns.
"""

import json
import os
import base64
from pathlib import Path

# ── Paths ──────────────────────────────────────────────────────────────────────
DATA_DIR    = Path("data")
SCORES_FILE = DATA_DIR / "scores.json"
RESUME_DIR  = DATA_DIR / "uploaded_resumes"
JD_DIR      = DATA_DIR / "uploaded_jd"


def _ensure_dirs():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    RESUME_DIR.mkdir(parents=True, exist_ok=True)
    JD_DIR.mkdir(parents=True, exist_ok=True)


# ── Score persistence ──────────────────────────────────────────────────────────

def load_scores() -> list[dict]:
    """Return sorted candidate list from disk.
    If `data/scores.json` does not exist, return candidates derived from uploaded resumes.
    """
    _ensure_dirs()
    if SCORES_FILE.exists():
        try:
            with open(SCORES_FILE) as f:
                data = json.load(f)
            return sorted(data, key=lambda x: x.get("final_score", 0), reverse=True)
        except (json.JSONDecodeError, OSError):
            return []

    # No scores file: build candidate list from uploaded resumes (only files present)
    candidates = []
    if RESUME_DIR.exists():
        for f in sorted(RESUME_DIR.iterdir()):
            if f.is_file() and f.suffix.lower() in (".pdf", ".docx"):
                cid = f.stem
                name = cid.replace("_", " ").replace("-", " ").title()
                candidates.append({
                    "candidate_id": cid,
                    "candidate_name": name,
                    "email": "",
                    "phone": "",
                    "display_label": name,
                    "final_score": 0.0,
                    "resume_file": f.name,
                })
    return candidates


def save_scores(candidates: list[dict]) -> None:
    """Write candidate list to disk."""
    _ensure_dirs()
    with open(SCORES_FILE, "w") as f:
        json.dump(candidates, f, indent=2)


def update_candidate_score(candidate_id: str, new_score: float) -> list[dict]:
    """
    Update one candidate's score in-place and persist.
    Returns the updated, re-sorted list.
    """
    candidates = load_scores()
    for c in candidates:
        if c["candidate_id"] == candidate_id:
            c["final_score"] = round(float(new_score), 2)
            break
    save_scores(candidates)
    return sorted(candidates, key=lambda x: x.get("final_score", 0), reverse=True)


def get_candidate(candidate_id: str) -> dict | None:
    """Return a single candidate dict by id, or None."""
    for c in load_scores():
        if c["candidate_id"] == candidate_id:
            return c
    return None


# ── Resume file helpers ────────────────────────────────────────────────────────

def get_resume_path(candidate_id: str) -> Path | None:
    """
    Look for a resume file whose stem matches candidate_id.
    Accepts .pdf and .docx.
    """
    for ext in (".pdf", ".docx"):
        p = RESUME_DIR / f"{candidate_id}{ext}"
        if p.exists():
            return p
    # Fallback: any file that contains candidate_id in name
    for f in RESUME_DIR.iterdir():
        if candidate_id in f.stem:
            return f
    return None


def resume_as_base64_pdf(candidate_id: str) -> str | None:
    """
    Returns base64-encoded PDF bytes for embedding in an <iframe>.
    Only works if the resume is a PDF.
    """
    path = get_resume_path(candidate_id)
    if path and path.suffix.lower() == ".pdf":
        return base64.b64encode(path.read_bytes()).decode()
    return None


# ── Stub data (used when pipeline hasn't run yet) ─────────────────────────────

STUB_CANDIDATES: list[dict] = [
    {
        "candidate_id":   "001",
        "candidate_name": "Arjun Mehra",
        "email":          "arjun.mehra@email.com",
        "phone":          "9876543210",
        "display_label":  "Arjun Mehra",
        "final_score":    94.0,
        "resume_file":    "arjun_mehra.pdf",
    },
    {
        "candidate_id":   "002",
        "candidate_name": "Priya Sharma",
        "email":          "priya.sharma@email.com",
        "phone":          "9876543211",
        "display_label":  "Priya Sharma",
        "final_score":    88.0,
        "resume_file":    "priya_sharma.pdf",
    },
    {
        "candidate_id":   "003",
        "candidate_name": "Rohan Verma",
        "email":          "rohan.verma@email.com",
        "phone":          "9876543212",
        "display_label":  "Rohan Verma",
        "final_score":    76.0,
        "resume_file":    "rohan_verma.pdf",
    },
    {
        "candidate_id":   "004",
        "candidate_name": "Sneha Kapoor",
        "email":          "sneha.kapoor@email.com",
        "phone":          "9876543213",
        "display_label":  "Sneha Kapoor",
        "final_score":    71.0,
        "resume_file":    "sneha_kapoor.pdf",
    },
    {
        "candidate_id":   "005",
        "candidate_name": "Dev Anand",
        "email":          "dev.anand@email.com",
        "phone":          "9876543214",
        "display_label":  "Dev Anand",
        "final_score":    58.0,
        "resume_file":    "dev_anand.pdf",
    },
]


def seed_stub_data() -> None:
    """Write stub data to scores.json if nothing exists yet and no resumes uploaded.
    This prevents demo names from showing when real resumes are present.
    """
    if not SCORES_FILE.exists():
        # if there are uploaded resumes, don't overwrite — let load_scores() derive candidates
        if RESUME_DIR.exists() and any(RESUME_DIR.iterdir()):
            return
        save_scores(STUB_CANDIDATES)
