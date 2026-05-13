import json
import os
import importlib
from pathlib import Path

import pandas as pd
import streamlit as st

try:
    pdf_viewer = importlib.import_module("streamlit_pdf_viewer").pdf_viewer
except Exception:
    pdf_viewer = None

from core.llm.gemini_client import GeminiClient
from utils.json_cleaner import extract_json
from utils.audit_guardrails import (
    log_human_override
)


st.set_page_config(layout="wide")

st.markdown(
    """
    <style>
    .profile-hero {
        padding: 1.25rem 1.5rem;
        border-radius: 18px;
        background: linear-gradient(135deg, rgba(17,24,39,0.96), rgba(31,41,55,0.90));
        color: white;
        margin-bottom: 1rem;
        box-shadow: 0 12px 35px rgba(15, 23, 42, 0.18);
    }
    .profile-hero h1 {
        margin: 0;
        font-size: 2rem;
        line-height: 1.2;
    }
    .profile-hero .subtext {
        margin-top: 0.35rem;
        color: rgba(255,255,255,0.82);
    }
    .recommendation-pill {
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        padding: 0.55rem 0.95rem;
        border-radius: 999px;
        font-weight: 700;
        font-size: 0.95rem;
        margin-bottom: 0.75rem;
    }
    .recommendation-hire {
        background: rgba(16,185,129,0.14);
        color: #047857;
        border: 1px solid rgba(16,185,129,0.22);
    }
    .recommendation-nohire {
        background: rgba(239,68,68,0.12);
        color: #b91c1c;
        border: 1px solid rgba(239,68,68,0.22);
    }
    .analysis-card {
        border: 1px solid rgba(148,163,184,0.22);
        border-radius: 16px;
        padding: 1rem 1.1rem;
        background: linear-gradient(180deg, rgba(255,255,255,0.98), rgba(248,250,252,0.96));
        box-shadow: 0 10px 28px rgba(15, 23, 42, 0.06);
    }
    .analysis-card h3 {
        margin-top: 0;
        margin-bottom: 0.35rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

candidate_id = st.session_state.get(
    "selected_candidate_id",
    None
)


if not candidate_id:

    st.warning("No candidate selected")
    st.stop()


def _load_json_file(path: str) -> dict:
    file_path = Path(path)
    if not file_path.exists():
        return {}
    try:
        with file_path.open("r", encoding="utf-8") as handle:
            return json.load(handle)
    except Exception:
        return {}


def _score_to_percent(score: float) -> float:
    try:
        value = float(score)
    except (TypeError, ValueError):
        return 0.0
    return round(value * 100, 1) if value <= 1 else round(value, 1)


def _score_to_ten(score: float) -> float:
    try:
        value = float(score)
    except (TypeError, ValueError):
        return 0.0
    return round(value * 10, 1) if value <= 1 else round(value, 1)


def _final_score_from_dimensions(skills_score: float, experience_score: float, education_score: float, projects_score: float, communication_score: float) -> float:
    return round(
        0.30 * float(skills_score or 0)
        + 0.25 * float(experience_score or 0)
        + 0.15 * float(education_score or 0)
        + 0.20 * float(projects_score or 0)
        + 0.10 * float(communication_score or 0),
        2,
    )


def _recommendation_from_score(final_score: float) -> tuple[str, str]:
    normalized = _score_to_ten(final_score)
    if normalized >= 7.5:
        return "Hire", "Strong overall fit"
    if normalized >= 5.5:
        return "Hire", "Borderline fit with review required"
    return "No Hire", "Current evidence is below the target threshold"


def _flatten_text_items(items, limit: int = 3) -> str:
    flattened = []
    for item in items or []:
        if isinstance(item, str):
            text = item.strip()
        elif isinstance(item, dict):
            text = (
                item.get("name")
                or item.get("title")
                or item.get("project_name")
                or item.get("skill")
                or item.get("value")
                or item.get("description")
                or ""
            )
            if not text:
                text = ", ".join(f"{key}: {value}" for key, value in item.items() if isinstance(value, str))
        else:
            text = str(item)

        if text:
            flattened.append(text)
        if len(flattened) >= limit:
            break

    return ", ".join(flattened)


def _build_score_rows(candidate_data: dict, jd_data: dict, resume_data: dict, analysis: dict | None = None) -> list[dict]:
    skills_score = float(candidate_data.get("skills_score", 0) or 0)
    experience_score = float(candidate_data.get("experience_score", 0) or 0)
    education_score = float(candidate_data.get("education_score", 0) or 0)
    projects_score = float(candidate_data.get("projects_score", 0) or 0)
    communication_score = float(candidate_data.get("communication_score", 0) or 0)
    final_score = float(candidate_data.get("final_score", 0) or 0)

    strengths = analysis.get("strengths", []) if analysis else []
    gaps = analysis.get("concerns", []) if analysis else []
    findings = analysis.get("rows", []) if analysis else []

    rows = []
    dimensions = [
        ("Skills", skills_score),
        ("Experience", experience_score),
        ("Education", education_score),
        ("Projects", projects_score),
        ("Communication", communication_score),
    ]

    for label, score in dimensions:
        matching_row = next((row for row in findings if row.get("dimension", "").lower() == label.lower()), {})
        justification = matching_row.get("justification") or matching_row.get("reason") or ""
        if not justification:
            if label == "Skills":
                source_items = _flatten_text_items(jd_data.get("skills_match", {}).get("required_skills", []), limit=4) or "the JD skill set"
                justification = f"Alignment is being measured against {source_items}."
            elif label == "Experience":
                source_items = _flatten_text_items(jd_data.get("experience_relevance", {}).get("responsibilities", []), limit=3) or "the JD responsibilities"
                justification = f"Experience is compared against {source_items}."
            elif label == "Education":
                justification = "Educational background and certifications are assessed."
            elif label == "Projects":
                source_items = _flatten_text_items(resume_data.get("projects", []), limit=3) or "resume projects and outcomes"
                justification = f"Projects are compared against {source_items}."
            else:  # Communication
                justification = "Communication skills and clarity assessed from resume presentation."

        rows.append({
            "Dimension": label,
            "Score": f"{score:.1f}/10",
            "Justification": justification,
            "Signal": matching_row.get("signal", "Positive" if score >= 6 else "Needs review"),
        })

    recommendation, recommendation_note = _recommendation_from_score(final_score)
    rows.append({
        "Dimension": "Overall Fit",
        "Score": f"{_score_to_ten(final_score):.1f}/10",
        "Justification": "; ".join(strengths[:2]) if strengths else recommendation_note,
        "Signal": recommendation,
    })

    if gaps:
        rows.append({
            "Dimension": "Risks",
            "Score": "-",
            "Justification": "; ".join(gaps[:2]),
            "Signal": "Watchlist",
        })

    return rows


@st.cache_data(show_spinner=False)
def _generate_llm_analysis(
    candidate_id: str,
    score_mtime: float,
    jd_mtime: float,
    resume_mtime: float,
    candidate_data: dict,
    jd_data: dict,
    resume_data: dict,
) -> dict:
    prompt = f"""
You are reviewing a candidate against a job description for hiring decision support.

Return only valid JSON with this schema:
{{
  "recommendation": "Hire" or "No Hire",
  "confidence": number from 0 to 100,
  "summary": "one short sentence",
  "strengths": ["short bullet 1", "short bullet 2"],
  "concerns": ["short bullet 1", "short bullet 2"],
  "rows": [
    {{"dimension": "Skills", "score": "8.0/10", "justification": "...", "signal": "Positive"}},
    {{"dimension": "Experience", "score": "7.0/10", "justification": "...", "signal": "Mixed"}},
    {{"dimension": "Projects", "score": "6.5/10", "justification": "...", "signal": "Positive"}}
  ]
}}

Candidate ID: {candidate_id}
Candidate score data: {json.dumps(candidate_data, ensure_ascii=False)}
Parsed JD: {json.dumps(jd_data, ensure_ascii=False)}
Parsed resume: {json.dumps(resume_data, ensure_ascii=False)}

Be concise, concrete, and grounded in the supplied fields. Avoid vague advice.
"""

    try:
        llm = GeminiClient()
        raw_response = llm.generate(prompt)
        analysis = extract_json(raw_response)
        if not isinstance(analysis, dict):
            raise ValueError("LLM response did not produce an object")
        return analysis
    except Exception:
        final_score = float(candidate_data.get("final_score", 0) or 0)
        recommendation, note = _recommendation_from_score(final_score)
        return {
            "recommendation": recommendation,
            "confidence": 55 if recommendation == "Hire" else 62,
            "summary": note,
            "strengths": [
                f"Skills score is {candidate_data.get('skills_score', 0):.1f}/10",
                f"Experience score is {candidate_data.get('experience_score', 0):.1f}/10",
            ],
            "concerns": [
                f"Final fit is {round(_score_to_percent(final_score), 1)}%",
            ],
            "rows": [],
        }


# =========================
# LOAD SCORE JSON
# =========================

score_path = f"data/scores/{candidate_id}.json"

if not os.path.exists(score_path):
    st.error("Candidate score file not found. Please process candidates again.")
    st.stop()

with open(score_path, "r") as f:
    candidate_data = json.load(f)

candidate_name = candidate_data.get(
    "candidate_name",
    st.session_state.get("selected_candidate_name", candidate_id)
)

parsed_jd = _load_json_file("data/parsed_jd/parsed_jd.json")
parsed_resume = _load_json_file(f"data/parsed_resumes/{candidate_id}.json")

score_mtime = os.path.getmtime(score_path)
jd_path = "data/parsed_jd/parsed_jd.json"
resume_path_json = f"data/parsed_resumes/{candidate_id}.json"
jd_mtime = os.path.getmtime(jd_path) if os.path.exists(jd_path) else 0.0
resume_mtime = os.path.getmtime(resume_path_json) if os.path.exists(resume_path_json) else 0.0

profile_final_score = _final_score_from_dimensions(
    candidate_data.get("skills_score", 0),
    candidate_data.get("experience_score", 0),
    candidate_data.get("education_score", 0),
    candidate_data.get("projects_score", 0),
    candidate_data.get("communication_score", 0),
)

analysis = _generate_llm_analysis(
    candidate_id,
    score_mtime,
    jd_mtime,
    resume_mtime,
    candidate_data,
    parsed_jd,
    parsed_resume,
)

score_rows = _build_score_rows(candidate_data, parsed_jd, parsed_resume, analysis)
recommendation = analysis.get("recommendation", _recommendation_from_score(candidate_data.get("final_score", 0))[0])
confidence = float(analysis.get("confidence", 0) or 0)
summary = analysis.get("summary", "")
phone_number = candidate_data.get("phone") or parsed_resume.get("phone") or "N/A"
summary_rows = pd.DataFrame([
    {
        "Name": candidate_name,
        "Mobile No.": phone_number,
        "Email": candidate_data.get("email", "N/A") or "N/A",
        "Score": f"{profile_final_score:.1f}/10",
        "Final Recommendation": recommendation,
    }
])


# =========================
# HEADER
# =========================

st.markdown(
    f"""
    <div class="profile-hero">
        <h1>{candidate_name}</h1>
        <div class="subtext">Candidate profile, scoring summary, and hiring recommendation</div>
    </div>
    """,
    unsafe_allow_html=True,
)

col1, col2 = st.columns([2, 1])


# =========================
# PROFILE DETAILS
# =========================

with col1:

    st.subheader("Candidate Information")

    rec_class = "recommendation-hire" if recommendation == "Hire" else "recommendation-nohire"
    st.markdown(
        f'<div class="recommendation-pill {rec_class}">{recommendation} • {confidence:.0f}% confidence</div>',
        unsafe_allow_html=True,
    )
    if candidate_data.get(
    "human_reviewed",
    False
):

        st.success(
            f"""
    Human Reviewed ✅

    Decision:
    {candidate_data.get('human_decision')}
    """
        )

    info_col1, info_col2, info_col3 = st.columns(3)
    info_col1.metric("Final Score (out of 10)", f"{profile_final_score:.1f}/10")
    info_col2.metric("Skills", f"{float(candidate_data.get('skills_score', 0) or 0):.1f}/10")
    info_col3.metric("Experience", f"{float(candidate_data.get('experience_score', 0) or 0):.1f}/10")

    edu_col1, edu_col2, edu_col3 = st.columns(3)
    edu_col1.metric("Education", f"{float(candidate_data.get('education_score', 0) or 0):.1f}/10")
    edu_col2.metric("Projects", f"{float(candidate_data.get('projects_score', 0) or 0):.1f}/10")
    edu_col3.metric("Communication", f"{float(candidate_data.get('communication_score', 0) or 0):.1f}/10")

    st.write(f"Email: {candidate_data.get('email', 'N/A')}")
    if summary:
        st.caption(summary)


    st.markdown("---")

    st.subheader("Candidate Summary")
    st.dataframe(
        summary_rows,
        use_container_width=True,
        height=110,
        hide_index=True,
        column_config={
            "Name": st.column_config.TextColumn("Name", width="medium"),
            "Mobile No.": st.column_config.TextColumn("Mobile No.", width="small"),
            "Email": st.column_config.TextColumn("Email", width="medium"),
            "Score": st.column_config.TextColumn("Score", width="small"),
            "Final Recommendation": st.column_config.TextColumn("Final Recommendation", width="small"),
        },
    )

    with st.expander("View detailed scoring breakdown", expanded=False):
        table_df = pd.DataFrame(score_rows)
        st.dataframe(
            table_df,
            use_container_width=True,
            height=290,
            hide_index=True,
            column_config={
                "Dimension": st.column_config.TextColumn("Dimension", width="medium"),
                "Score": st.column_config.TextColumn("Score", width="small"),
                "Justification": st.column_config.TextColumn("Justification", width="large"),
                "Signal": st.column_config.TextColumn("Signal", width="small"),
            },
        )

    st.markdown(
        """
        <div class="analysis-card">
            <h3>Hiring Summary</h3>
            <p style="margin:0; color:#334155;">This table combines the weighted score with an LLM-backed judgment so the reviewer can quickly see why this candidate was ranked here.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


    # =========================
    # SCORE EDITING
    # =========================

    st.subheader("Edit Scores")
    st.warning(
        """
    AI-generated scores are recommendations only.

    Final hiring decisions require
    human recruiter review.
    """
    )
    skills_score = st.slider(
        "Skills Score",
        0,
        10,
        int(candidate_data.get(
            "skills_score",
            0
        ))
    )

    experience_score = st.slider(
        "Experience Score",
        0,
        10,
        int(candidate_data.get(
            "experience_score",
            0
        ))
    )

    education_score = st.slider(
        "Education Score",
        0,
        10,
        int(candidate_data.get(
            "education_score",
            0
        ))
    )

    projects_score = st.slider(
        "Projects Score",
        0,
        10,
        int(candidate_data.get(
            "projects_score",
            0
        ))
    )

    communication_score = st.slider(
        "Communication Score",
        0,
        10,
        int(candidate_data.get(
            "communication_score",
            0
        ))
    )
    override_reason = st.text_area(

    "Recruiter Override Reason",

    value=candidate_data.get(
        "override_reason",
        ""
    ),

    placeholder="""
                Example:
                Strong internship experience,
                good communication,
                excellent project quality...
                """
                )
    human_decision = st.selectbox(

    "Final Recruiter Decision",

    [
        "Approved",
        "Rejected",
        "Needs Further Review"
    ],

    index=[
        "Approved",
        "Rejected",
        "Needs Further Review"
    ].index(
        candidate_data.get(
            "human_decision",
            "Needs Further Review"
        )
    )
)

    # Final weighted score
    final_score = (
        0.30 * skills_score
        + 0.25 * experience_score
        + 0.15 * education_score
        + 0.20 * projects_score
        + 0.10 * communication_score
    )


    st.metric(
        "Updated Final Score",
        round(final_score, 2)
    )


    if st.button("💾 Save Updated Scores"):

        candidate_data[
            "skills_score"
        ] = skills_score

        candidate_data[
            "experience_score"
        ] = experience_score

        candidate_data[
            "education_score"
        ] = education_score

        candidate_data[
            "projects_score"
        ] = projects_score

        candidate_data[
            "communication_score"
        ] = communication_score

        candidate_data[
            "final_score"
        ] = round(final_score, 2)
        candidate_data[
            "override_reason"
        ] = override_reason

        candidate_data[
            "human_decision"
        ] = human_decision

        candidate_data[
            "human_reviewed"
        ] = True

        log_human_override({

    "candidate_id":
    candidate_id,

    "candidate_name":
    candidate_name,

    "original_score":
    profile_final_score,

    "updated_score":
    round(final_score, 2),

    "override_reason":
    override_reason,

    "human_decision":
    human_decision
})

        with open(score_path, "w") as f:
            json.dump(
                candidate_data,
                f,
                indent=4
            )

        st.success(
            "Scores updated successfully"
        )


# =========================
# PDF VIEWER
# =========================

with col2:

    st.subheader("Resume Preview")

    source_file = candidate_data.get("source_file", "")

    resume_path = os.path.join(
        "data/uploaded_resumes",
        source_file
    ) if source_file else ""

    if resume_path and os.path.exists(resume_path):

        if pdf_viewer is not None and resume_path.lower().endswith(".pdf"):
            pdf_viewer(resume_path)
        else:
            st.info("Inline PDF preview unavailable. Use download below.")

        with open(resume_path, "rb") as f:
            st.download_button(
                "Download Resume",
                data=f,
                file_name=os.path.basename(resume_path),
                mime="application/octet-stream"
            )

    else:
        st.warning("Resume PDF not found")