"""
pages/2_Results.py  —  Ranked table + Candidate Profile + PDF export
"""

import streamlit as st
import sys
import os
from pathlib import Path
import base64

sys.path.insert(0, str(Path(__file__).parent.parent))

from frontend.utils.data_store import (
    load_scores,
    update_candidate_score,
    get_candidate,
    get_resume_path,
    resume_as_base64_pdf,
)
from frontend.utils.pdf_generator import generate_pdf_report


# =====================================
# PAGE CONFIG
# =====================================
st.set_page_config(
    page_title="HR Shortlisting — Results",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# =====================================
# CSS
# =====================================
css_path = Path(__file__).parent.parent / "frontend" / "styles" / "style.css"
if css_path.exists():
    st.markdown(f"<style>{css_path.read_text()}</style>", unsafe_allow_html=True)


# =====================================
# HELPERS
# =====================================
AVATAR_PALETTES = [
    ("background:#D1EDE4;color:#0F6E56", "teal"),
    ("background:#D3E5F9;color:#185FA5", "blue"),
    ("background:#FAD9CC;color:#993C1D", "coral"),
    ("background:#FAE5C0;color:#854F0B", "amber"),
    ("background:#D8D5F8;color:#3C3489", "purple"),
    ("background:#F4C0D1;color:#993556", "pink"),
]

def av(idx: int) -> str:
    return AVATAR_PALETTES[idx % len(AVATAR_PALETTES)][0]

def initials(name: str) -> str:
    parts = name.strip().split()
    if len(parts) >= 2:
        return (parts[0][0] + parts[-1][0]).upper()
    return name[:2].upper()

def badge(score: float) -> tuple[str, str]:
    if score >= 85: return "bg-green",  "Top Match"
    if score >= 70: return "bg-green",  "Strong Fit"
    if score >= 55: return "bg-amber",  "Partial Fit"
    return "bg-blue", "Low Match"

def bar_cls(score: float) -> str:
    if score >= 75: return "c-bar-high"
    if score >= 55: return "c-bar-mid"
    return "c-bar-low"


# =====================================
# SESSION DEFAULTS
# =====================================
if "selected_id" not in st.session_state:
    st.session_state.selected_id = None
if "score_input" not in st.session_state:
    st.session_state.score_input = None


# =====================================
# LOAD DATA
# =====================================
candidates = load_scores()   # sorted desc by final_score


# =====================================
# BACK LINK
# =====================================
st.markdown(
    '<a class="back-link" href="/" target="_self">← Back to Upload</a>',
    unsafe_allow_html=True,
)


# =====================================
# HEADER
# =====================================
st.markdown("""
<div style="margin-bottom:4px;">
    <div class="hero-badge">◈ &nbsp; RESULTS</div>
    <h1 class="hero-title" style="font-size:42px!important;">Ranked<br>Candidates</h1>
</div>
""", unsafe_allow_html=True)


# =====================================
# EMPTY STATE
# =====================================
if not candidates:
    st.markdown("""
    <div class="empty-state">
        <div style="font-size:32px;opacity:.3;">◈</div>
        <p>No candidates yet.<br>
        Upload a Job Description and resumes on the main page,<br>
        then click <b>Process Candidates</b>.</p>
    </div>
    """, unsafe_allow_html=True)
    st.stop()


# =====================================
# TWO-COLUMN LAYOUT: TABLE | PROFILE
# =====================================
left_col, right_col = st.columns([1, 1], gap="large")


# ───────────────────────────────────────
# LEFT — RANKED TABLE
# ───────────────────────────────────────
with left_col:
    st.markdown(
        f'<div class="results-meta">{len(candidates)} candidates · sorted by score</div>',
        unsafe_allow_html=True,
    )

    for idx, c in enumerate(candidates):
        cid    = c["candidate_id"]
        name   = c.get("candidate_name", "Unknown")
        email  = c.get("email", "—")
        score  = float(c.get("final_score", 0))
        rank   = idx + 1
        is_sel = (st.session_state.selected_id == cid)

        bc, bt    = badge(score)
        selected_cls = "selected" if is_sel else ""
        rank_cls  = "gold" if rank == 1 else ""
        av_style  = av(idx)
        ini       = initials(name)
        barcls    = bar_cls(score)
        barw      = int(score)

        card_html = f"""
        <div class="cand-card {selected_cls}" id="card-{cid}">
            <span class="c-rank {rank_cls}">{str(rank).zfill(2)}</span>
            <div class="c-avatar" style="{av_style}">{ini}</div>
            <div class="c-info">
                <div class="c-name">{name}</div>
                <div class="c-email">{email}</div>
                <span class="c-badge {bc}">{bt}</span>
            </div>
            <div class="c-score-block">
                <div class="c-score-num">{int(score)}<span class="c-score-pct">%</span></div>
                <div class="c-bar-bg">
                    <div class="c-bar-fill {barcls}" style="width:{barw}%;"></div>
                </div>
            </div>
        </div>
        """
        st.markdown(card_html, unsafe_allow_html=True)

        # Invisible button overlay — Streamlit's click mechanism
        if st.button(
            f"Select {name}",
            key=f"btn_{cid}",
            use_container_width=True,
        ):
            st.session_state.selected_id    = cid
            st.session_state.score_input    = score
            st.rerun()

        # Hide the real button visually, card HTML is the visual
        st.markdown("""
        <style>
        [data-testid="stBaseButton-secondary"] {
            opacity: 0 !important;
            height: 0 !important;
            padding: 0 !important;
            margin: -8px 0 0 !important;
            border: none !important;
            pointer-events: all !important;
        }
        </style>
        """, unsafe_allow_html=True)


# ───────────────────────────────────────
# RIGHT — CANDIDATE PROFILE
# ───────────────────────────────────────
with right_col:

    sel_id = st.session_state.selected_id

    if sel_id is None:
        st.markdown("""
        <div class="empty-state" style="margin-top:48px;">
            <div style="font-size:24px;opacity:.25;">☞</div>
            <p>Click any candidate on the left<br>to view their full profile.</p>
        </div>
        """, unsafe_allow_html=True)

    else:
        c = get_candidate(sel_id)
        if c is None:
            st.warning("Candidate not found.")
            st.stop()

        name   = c.get("candidate_name", "Unknown")
        email  = c.get("email", "—")
        score  = float(c.get("final_score", 0))
        idx_av = next((i for i, x in enumerate(candidates)
                       if x["candidate_id"] == sel_id), 0)
        av_style = av(idx_av)
        ini      = initials(name)
        bc, bt   = badge(score)

        # ── Profile header card ──────────────────────────────────────────
        st.markdown(f"""
        <div class="profile-panel">
            <div class="profile-header">
                <div class="profile-avatar" style="{av_style}">{ini}</div>
                <div style="flex:1;min-width:0;">
                    <div class="profile-name">{name}</div>
                    <div class="profile-email">{email}</div>
                    <span class="c-badge {bc}" style="margin-top:8px;display:inline-block;">{bt}</span>
                </div>
                <div class="profile-score-display">
                    <div class="psd-num">{int(score)}<span style="font-size:20px;color:#6B6B66">%</span></div>
                    <div class="psd-label">Match Score</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # ── Score editor ─────────────────────────────────────────────────
        st.markdown('<div class="section-label" style="margin-top:20px;">Edit Score</div>',
                    unsafe_allow_html=True)

        if st.session_state.score_input is None:
            st.session_state.score_input = score

        new_score = st.number_input(
            "Recruiter Score Override (0 – 100)",
            min_value=0.0,
            max_value=100.0,
            value=float(st.session_state.score_input),
            step=0.5,
            format="%.1f",
            label_visibility="collapsed",
            key=f"score_editor_{sel_id}",
        )

        save_col, _ = st.columns([1, 2])
        with save_col:
            if st.button("💾  Save Score", key=f"save_{sel_id}", use_container_width=True):
                update_candidate_score(sel_id, new_score)
                st.session_state.score_input = new_score
                st.success(f"Score updated to {new_score:.1f}%")
                st.rerun()

        # ── Resume viewer ────────────────────────────────────────────────
        st.markdown('<div class="section-label" style="margin-top:20px;">Resume</div>',
                    unsafe_allow_html=True)

        b64 = resume_as_base64_pdf(sel_id)

        if b64:
            pdf_iframe = f"""
            <iframe
                src="data:application/pdf;base64,{b64}"
                width="100%"
                height="520"
                style="border:0.5px solid rgba(0,0,0,0.13);border-radius:8px;"
                type="application/pdf"
            ></iframe>
            """
            st.markdown(pdf_iframe, unsafe_allow_html=True)

            # Also offer raw download
            resume_path = get_resume_path(sel_id)
            if resume_path:
                with open(resume_path, "rb") as f:
                    st.download_button(
                        label="⬇  Download Resume PDF",
                        data=f,
                        file_name=resume_path.name,
                        mime="application/pdf",
                        key=f"dl_resume_{sel_id}",
                        use_container_width=True,
                    )
        else:
            resume_path = get_resume_path(sel_id)
            if resume_path:
                st.info(
                    f"Resume file found: **{resume_path.name}**  \n"
                    "Only PDF resumes can be previewed inline. "
                    "DOCX resumes can be downloaded below."
                )
                with open(resume_path, "rb") as f:
                    st.download_button(
                        label="⬇  Download Resume",
                        data=f,
                        file_name=resume_path.name,
                        mime="application/octet-stream",
                        key=f"dl_docx_{sel_id}",
                        use_container_width=True,
                    )
            else:
                st.markdown("""
                <div style="border:0.5px dashed rgba(0,0,0,0.15);border-radius:8px;
                     padding:32px;text-align:center;">
                    <div style="font-size:20px;opacity:.3;margin-bottom:8px;">📄</div>
                    <p style="font-family:'DM Mono',monospace;font-size:12px;color:#6B6B66;">
                        No resume file found for this candidate.<br>
                        Make sure the resume is saved in <code>data/uploaded_resumes/</code>
                    </p>
                </div>
                """, unsafe_allow_html=True)


# =====================================
# PDF EXPORT
# =====================================
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown('<div class="section-label">Export Report</div>', unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:0.5px solid rgba(0,0,0,0.13);
     border-radius:10px;padding:20px 24px;margin-bottom:8px;">
    <p style="font-family:'DM Mono',monospace;font-size:12px;color:#6B6B66;margin-bottom:12px;">
        Download the full ranked table as a formatted PDF report.
    </p>
</div>
""", unsafe_allow_html=True)

pdf_name_col, pdf_btn_col = st.columns([3, 1])

with pdf_name_col:
    pdf_filename = st.text_input(
        "PDF filename",
        value="candidate_ranking_report",
        label_visibility="collapsed",
        placeholder="candidate_ranking_report",
    )

with pdf_btn_col:
    gen_pdf = st.button("Generate PDF", use_container_width=True)

if gen_pdf:
    output_dir = Path("data/reports")
    output_dir.mkdir(parents=True, exist_ok=True)
    clean_name = (pdf_filename.strip() or "candidate_ranking_report").replace(" ", "_")
    output_path = str(output_dir / f"{clean_name}.pdf")

    with st.spinner("Building PDF report…"):
        generate_pdf_report(candidates, output_path)

    with open(output_path, "rb") as f:
        st.download_button(
            label="⬇  Download Report",
            data=f.read(),
            file_name=f"{clean_name}.pdf",
            mime="application/pdf",
            use_container_width=True,
        )
    st.success(f"Report ready — {len(candidates)} candidates included.")
