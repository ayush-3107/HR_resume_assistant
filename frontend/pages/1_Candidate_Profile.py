import streamlit as st
import json
import os

try:
    from streamlit_pdf_viewer import pdf_viewer
except ImportError:
    pdf_viewer = None


st.set_page_config(layout="wide")

candidate_id = st.session_state.get(
    "selected_candidate_id",
    None
)


if not candidate_id:

    st.warning("No candidate selected")
    st.stop()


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


# =========================
# HEADER
# =========================

st.title(candidate_name)

col1, col2 = st.columns([2, 1])


# =========================
# PROFILE DETAILS
# =========================

with col1:

    st.subheader("Candidate Information")

    st.write(
        f"Email: {candidate_data.get('email', 'N/A')}"
    )

    st.write(
        f"Final Score: {candidate_data.get('final_score', 0)}"
    )


    st.markdown("---")


    # =========================
    # SCORE EDITING
    # =========================

    st.subheader("Edit Scores")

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

    projects_score = st.slider(
        "Projects Score",
        0,
        10,
        int(candidate_data.get(
            "projects_score",
            0
        ))
    )


    # Final weighted score
    final_score = (
        0.45 * skills_score
        + 0.35 * experience_score
        + 0.20 * projects_score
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
            "projects_score"
        ] = projects_score

        candidate_data[
            "final_score"
        ] = round(final_score, 2)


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