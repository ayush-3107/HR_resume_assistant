import os
import json
import time

import pandas as pd
import streamlit as st

from core.pipeline.pipeline_runner import (
    run_complete_pipeline
)

from frontend.utils.data_loader import (
    load_candidate_scores
)

from frontend.utils.pdf_generator import (
    generate_pdf_report
)

from frontend.utils.error_handler import (
    AppErrorHandler
)

from frontend.components.status_tracker import (
    StatusTracker
)

from frontend.components.metric_cards import (
    render_metrics
)

from utils.file_guardrails import (
    validate_uploaded_file
)


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="HR Resume Shortlisting Agent",
    layout="wide"
)


# ============================================================
# LOAD CSS
# ============================================================

with open(
    "frontend/styles/style.css",
    encoding="utf-8"
) as f:

    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )


# ============================================================
# SESSION STATE
# ============================================================

if "pipeline_completed" not in st.session_state:

    st.session_state.pipeline_completed = False


# ============================================================
# HELPERS
# ============================================================

def save_uploaded_file(
    uploaded_file,
    folder
):

    os.makedirs(folder, exist_ok=True)

    path = os.path.join(
        folder,
        uploaded_file.name
    )

    with open(path, "wb") as f:

        f.write(
            uploaded_file.getbuffer()
        )

    return path


# ============================================================
# HERO HEADER
# ============================================================

st.markdown(
    """
    <div class='hero-container'>

        <div class='hero-badge'>
            AI HR ASSISTANT
        </div>

        <h1 class='hero-title'>
            Resume Shortlisting Agent
        </h1>

        <p class='hero-subtitle'>
            JD Matching
            <span>•</span>
            Semantic Ranking
            <span>•</span>
            Candidate Evaluation
        </p>

    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# MAIN LAYOUT
# ============================================================

left_col, right_col = st.columns(2)


# ============================================================
# JD SECTION
# ============================================================

with left_col:

    st.markdown(
        "## 📄 Job Description"
    )

    jd_option = st.radio(
        "Choose JD Input Method",
        [
            "Write JD",
            "Upload JD File"
        ]
    )

    jd_text = ""

    jd_file = None

    if jd_option == "Write JD":

        jd_text = st.text_area(
            "Paste Job Description",
            height=300,
            placeholder="""
Example:

We are looking for a Backend Engineer with:
- Python
- FastAPI
- Docker
- REST APIs
- SQL
"""
        )

    else:

        jd_file = st.file_uploader(
            "Upload JD PDF/DOCX",
            type=["pdf", "docx"]
        )


# ============================================================
# RESUME SECTION
# ============================================================

with right_col:

    st.markdown(
        "## 📂 Upload Resumes"
    )

    resume_files = st.file_uploader(
        "Upload Multiple Resumes",
        type=["pdf", "docx"],
        accept_multiple_files=True
    )

    st.info(
        "Upload multiple candidate resumes "
        "for semantic evaluation."
    )


# ============================================================
# PROCESS BUTTON
# ============================================================

st.markdown("---")

process_clicked = st.button(
    "🚀 Process Candidates",
    width='stretch'
)


# ============================================================
# PROCESS PIPELINE
# ============================================================

if process_clicked:

    # --------------------------------------------------------
    # VALIDATION
    # --------------------------------------------------------

    if (
        jd_option == "Write JD"
        and not jd_text.strip()
    ):

        st.error(
            "Please enter Job Description."
        )

        st.stop()

    if (
        jd_option == "Upload JD File"
        and jd_file is None
    ):

        st.error(
            "Please upload JD file."
        )

        st.stop()

    if not resume_files:

        st.error(
            "Please upload resumes."
        )

        st.stop()

    # --------------------------------------------------------
    # SAVE JD
    # --------------------------------------------------------

    os.makedirs(
        "data/uploaded_jd",
        exist_ok=True
    )

    if jd_option == "Write JD":

        jd_path = (
            "data/uploaded_jd/manual_jd.txt"
        )

        with open(
            jd_path,
            "w",
            encoding="utf-8"
        ) as f:

            f.write(jd_text)

    else:

        jd_path = save_uploaded_file(
            jd_file,
            "data/uploaded_jd"
        )

    # --------------------------------------------------------
    # SAVE RESUMES
    # --------------------------------------------------------

    resume_paths = []

    for resume in resume_files:

        valid, msg = validate_uploaded_file(
            resume
        )

        if not valid:

            st.error(
                f"{resume.name}: {msg}"
            )

            st.stop()

        path = save_uploaded_file(
            resume,
            "data/uploaded_resumes"
        )

        resume_paths.append(path)

    # --------------------------------------------------------
    # STATUS TRACKER
    # --------------------------------------------------------

    tracker = StatusTracker()

    try:

        tracker.update(
            "Reading Job Description..."
        )

        time.sleep(0.4)

        tracker.update(
            "Parsing Job Description..."
        )

        time.sleep(0.4)

        tracker.update(
            "Processing Resume Files..."
        )

        time.sleep(0.4)

        tracker.update(
            "Generating Semantic Embeddings..."
        )

        time.sleep(0.4)

        tracker.update(
            "Computing Candidate Scores..."
        )

        # ----------------------------------------------------
        # RUN PIPELINE
        # ----------------------------------------------------

        run_complete_pipeline(
            jd_path,
            resume_paths
        )

        tracker.update(
            "Pipeline Completed Successfully",
            "success"
        )

        st.session_state.pipeline_completed = True

        st.success(
            "Candidates processed successfully!"
        )

        time.sleep(1)

        st.rerun()

    except Exception as e:

        tracker.update(
            "Pipeline Failed",
            "error"
        )

        AppErrorHandler.handle_error(e)

        st.stop()


# ============================================================
# LOAD SCORES
# ============================================================

scores = load_candidate_scores()


# ============================================================
# RESULTS SECTION
# ============================================================

if scores:

    st.markdown("---")

    st.markdown(
        "## 🏆 Ranked Candidates"
    )
    st.info(
        """
    AI-generated scores are recommendations only.

    Final hiring decisions require
    human recruiter review.
    """
    )
    # --------------------------------------------------------
    # DATAFRAME
    # --------------------------------------------------------

    df = pd.DataFrame(scores)

    df = df.sort_values(
        by="final_score",
        ascending=False
    )

    df.index = range(
        1,
        len(df) + 1
    )

    # --------------------------------------------------------
    # METRICS
    # --------------------------------------------------------

    render_metrics(df)

    # --------------------------------------------------------
    # TABLE
    # --------------------------------------------------------

    st.dataframe(
        df,
        width='stretch',
        height=500
    )

    # ========================================================
    # PROFILE SELECTION
    # ========================================================

    st.markdown("---")

    selected_label = st.selectbox(
        "🔍 View Candidate Profile",
        df["display_label"]
    )

    selected_row = df[
        df["display_label"]
        == selected_label
    ].iloc[0]

    st.session_state[
        "selected_candidate_id"
    ] = selected_row[
        "candidate_id"
    ]

    st.session_state[
        "selected_candidate_name"
    ] = selected_row[
        "candidate_name"
    ]

    # ========================================================
    # PROFILE PAGE
    # ========================================================

    st.page_link(
        "pages/1_Candidate_Profile.py",
        label="📄 Open Candidate Profile",
        icon="📄"
    )

    # ========================================================
    # PDF REPORT
    # ========================================================

    st.markdown("---")

    st.markdown(
        "## 📥 Generate PDF Report"
    )

    report_name = st.text_input(
        "Enter PDF Report Name",
        value="candidate_ranking_report"
    )

    if st.button(
        "Generate PDF",
        width='stretch'
    ):

        try:

            os.makedirs(
                "data/reports",
                exist_ok=True
            )

            output_path = os.path.join(
                "data/reports",
                f"{report_name}.pdf"
            )

            generate_pdf_report(
                df.to_dict("records"),
                output_path
            )

            with open(
                output_path,
                "rb"
            ) as f:

                st.download_button(
                    label="⬇️ Download Report",
                    data=f,
                    file_name=(
                        f"{report_name}.pdf"
                    ),
                    mime="application/pdf"
                )

        except Exception as e:

            AppErrorHandler.handle_error(e)


# ============================================================
# EMPTY STATE
# ============================================================

else:

    st.markdown("---")

    st.markdown(
        """
        <div class="empty-state">

            <h3>
                Upload resumes to begin
            </h3>

            <p>
                The system will:
                <br><br>

                • Parse resumes
                <br>

                • Generate embeddings
                <br>

                • Compute semantic similarity
                <br>

                • Rank candidates automatically
                <br>

                • Allow recruiter score overrides

            </p>

        </div>
        """,
        unsafe_allow_html=True
    )
