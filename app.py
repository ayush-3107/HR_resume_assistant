import streamlit as st
import pandas as pd
import os
import json
import shutil

from core.pipeline.pipeline_runner import (
    run_complete_pipeline
)

from frontend.utils.data_loader import (
    load_candidate_scores
)

from frontend.utils.pdf_generator import (
    generate_pdf_report
)


# =====================================
# CLEANUP GENERATED DATA ON STARTUP
# =====================================

def cleanup_generated_data():
    """Delete all generated profiles, scores, and parsed data on app restart."""
    folders_to_clear = [
        "data/candidate_profiles",
        "data/scores",
        "data/parsed_resumes",
        "data/parsed_jd",
        "data/embeddings",
    ]
    for folder in folders_to_clear:
        if os.path.exists(folder):
            try:
                shutil.rmtree(folder)
                os.makedirs(folder, exist_ok=True)
            except Exception as e:
                print(f"Warning: Could not clear {folder}: {e}")

# Run cleanup only on first app load (not on reruns)
if "cleanup_done" not in st.session_state:
    cleanup_generated_data()
    st.session_state.cleanup_done = True


# =====================================
# PAGE CONFIG
# =====================================

st.set_page_config(
    page_title="HR Resume Shortlisting Agent",
    layout="wide"
)


# =====================================
# LOAD CSS
# =====================================

with open("frontend/styles/style.css") as f:

    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )


# =====================================
# HELPER FUNCTIONS
# =====================================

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
        f.write(uploaded_file.getbuffer())

    return path


# =====================================
# HEADER
# =====================================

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
            JD Matching • Semantic Ranking • Candidate Evaluation
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


# =====================================
# MAIN LAYOUT
# =====================================

left_col, right_col = st.columns(2)


# =====================================
# JD INPUT SECTION
# =====================================

with left_col:

    st.markdown("## 📄 Job Description")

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


# =====================================
# RESUME UPLOAD SECTION
# =====================================

with right_col:

    st.markdown("## 📂 Upload Resumes")

    resume_files = st.file_uploader(
        "Upload Multiple Resumes",
        type=["pdf", "docx"],
        accept_multiple_files=True
    )

    st.info(
        "Upload multiple candidate resumes "
        "for semantic evaluation."
    )


# =====================================
# PROCESS BUTTON
# =====================================

st.markdown("---")

process_clicked = st.button(
    "🚀 Process Candidates",
    use_container_width=True
)


# =====================================
# PROCESS PIPELINE
# =====================================

if process_clicked:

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


    # =====================================
    # SAVE JD
    # =====================================

    os.makedirs(
        "data/uploaded_jd",
        exist_ok=True
    )

    if jd_option == "Write JD":

        jd_path = (
            "data/uploaded_jd/manual_jd.txt"
        )

        with open(jd_path, "w") as f:
            f.write(jd_text)

    else:

        jd_path = save_uploaded_file(
            jd_file,
            "data/uploaded_jd"
        )


    # =====================================
    # SAVE RESUMES
    # =====================================

    resume_paths = []

    for resume in resume_files:

        path = save_uploaded_file(
            resume,
            "data/uploaded_resumes"
        )

        resume_paths.append(path)


    # =====================================
    # RUN COMPLETE PIPELINE
    # =====================================

    try:
        with st.spinner(
            "Processing candidates..."
        ):
            run_complete_pipeline(
                jd_path,
                resume_paths
            )

        st.success(
            "Candidates processed successfully!"
        )

    except Exception as e:
        st.error(
            f"Error processing candidates: {str(e)}"
        )
        st.stop()

    st.rerun()


# =====================================
# LOAD SCORES
# =====================================

scores = load_candidate_scores()


# =====================================
# RANKED TABLE
# =====================================

if scores:

    st.markdown("---")

    st.markdown(
        "## 🏆 Ranked Candidates"
    )

    df = pd.DataFrame(scores)

    df = df.sort_values(
        by="final_score",
        ascending=False
    )

    df.index = range(1, len(df) + 1)

    st.dataframe(
        df,
        use_container_width=True,
        height=500
    )


    # =====================================
    # SELECT CANDIDATE
    # =====================================

    st.markdown("---")

    selected_label = st.selectbox(
        "🔍 View Candidate Profile",
        df["display_label"]
    )

    selected_row = df[
        df["display_label"] == selected_label
    ].iloc[0]

    st.session_state[
        "selected_candidate_id"
    ] = selected_row["candidate_id"]

    st.session_state[
        "selected_candidate_name"
    ] = selected_row["candidate_name"]


    # =====================================
    # OPEN PROFILE PAGE BUTTON
    # =====================================

    st.page_link(
        "pages/1_Candidate_Profile.py",
        label="📄 Open Candidate Profile",
        icon="📄"
    )


    # =====================================
    # PDF REPORT GENERATION
    # =====================================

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
        use_container_width=True
    ):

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

        with open(output_path, "rb") as f:

            st.download_button(
                label="⬇️ Download Report",
                data=f,
                file_name=f"{report_name}.pdf",
                mime="application/pdf"
            )


# =====================================
# EMPTY STATE
# =====================================

else:

    st.markdown("---")

    st.info(
        """
Upload a Job Description and candidate resumes.

The system will:
- Parse resumes
- Generate embeddings
- Compute semantic similarity
- Rank candidates automatically
- Allow recruiter score overrides
"""
    )


