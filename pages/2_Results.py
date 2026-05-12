"""
pages/2_Results.py  —  Candidate Results: Ranked Table + PDF Export + Profile Modal
Drop this file into your  pages/  folder, replacing the old 2_Results.py.

Dependencies (all already used by the project):
    pip install streamlit reportlab
"""

import json
import io
import math
from pathlib import Path
import sys

import streamlit as st

sys.path.insert(0, str(Path(__file__).parent.parent))

from frontend.utils.data_store import load_scores, RESUME_DIR

# ──────────────────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ──────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="HR Shortlisting — Results",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ──────────────────────────────────────────────────────────────────────────────
# CSS  (matches the upload page palette + adds Results-specific styles)
# ──────────────────────────────────────────────────────────────────────────────
css_path = Path("frontend/styles/style.css")
base_css = css_path.read_text() if css_path.exists() else ""

st.markdown(
    f"<style>{base_css}</style>",
    unsafe_allow_html=True,
)

st.markdown(
    """
<style>
/* ── Google Fonts ── */
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Syne:wght@700;800&family=Inter:wght@400;500;600&display=swap');

/* ── Root tokens ── */
:root {
    --cream:   #F5F4EE;
    --ink:     #1A1A18;
    --green:   #2D6A4F;
    --green-lt:#52B788;
    --amber:   #E9C46A;
    --red:     #E76F51;
    --card-bg: #FFFFFF;
    --border:  rgba(0,0,0,0.10);
    --shadow:  0 2px 16px rgba(0,0,0,0.07);
}

/* ── Hero ── */
.res-hero {
    background: var(--ink);
    border-radius: 18px;
    padding: 40px 48px 36px;
    margin-bottom: 32px;
    display: flex;
    align-items: flex-end;
    justify-content: space-between;
    gap: 24px;
    flex-wrap: wrap;
}
.res-hero-left h1 {
    font-family: 'Syne', sans-serif;
    font-size: clamp(28px, 4vw, 44px);
    font-weight: 800;
    color: #fff;
    margin: 0 0 6px;
    letter-spacing: -1px;
}
.res-hero-left p {
    font-family: 'DM Mono', monospace;
    font-size: 13px;
    color: rgba(255,255,255,0.55);
    margin: 0;
}
.res-stat-chips {
    display: flex;
    gap: 12px;
    flex-wrap: wrap;
}
.res-stat-chip {
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.14);
    border-radius: 10px;
    padding: 10px 20px;
    text-align: center;
}
.res-stat-chip .val {
    font-family: 'Syne', sans-serif;
    font-size: 22px;
    font-weight: 700;
    color: #fff;
    display: block;
}
.res-stat-chip .lbl {
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    color: rgba(255,255,255,0.45);
    text-transform: uppercase;
    letter-spacing: 0.08em;
}

/* ── Table card ── */
.table-card {
    background: var(--card-bg);
    border-radius: 16px;
    border: 1px solid var(--border);
    box-shadow: var(--shadow);
    overflow: hidden;
    margin-bottom: 28px;
}
.table-header {
    display: grid;
    grid-template-columns: 48px 1fr 130px 120px 110px 80px;
    padding: 12px 20px;
    background: var(--ink);
    gap: 12px;
    align-items: center;
}
.table-header span {
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    color: rgba(255,255,255,0.45);
    text-transform: uppercase;
    letter-spacing: 0.1em;
    font-weight: 500;
}
.table-row {
    display: grid;
    grid-template-columns: 48px 1fr 130px 120px 110px 80px;
    padding: 14px 20px;
    gap: 12px;
    align-items: center;
    border-bottom: 1px solid var(--border);
    transition: background 0.15s ease;
}
.table-row:last-child { border-bottom: none; }
.table-row:hover { background: #F9F8F3; }

/* rank badge */
.rank-badge {
    width: 32px; height: 32px;
    border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    font-family: 'DM Mono', monospace;
    font-size: 13px;
    font-weight: 500;
    flex-shrink: 0;
}
.rank-1 { background: #FFD700; color: #5a4000; }
.rank-2 { background: #C0C0C0; color: #3a3a3a; }
.rank-3 { background: #CD7F32; color: #fff; }
.rank-n { background: #F0EFE9; color: var(--ink); }

/* avatar */
.avatar {
    width: 36px; height: 36px;
    border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    font-family: 'Syne', sans-serif;
    font-size: 14px;
    font-weight: 700;
    color: #fff;
    flex-shrink: 0;
    text-transform: uppercase;
}

/* candidate cell */
.cand-cell {
    display: flex;
    align-items: center;
    gap: 12px;
    min-width: 0;
}
.cand-info { min-width: 0; }
.cand-name {
    font-family: 'Inter', sans-serif;
    font-size: 14px;
    font-weight: 600;
    color: var(--ink);
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}
.cand-file {
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    color: #888;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}

/* score bar */
.score-cell { width: 130px; }
.score-bar-bg {
    height: 6px;
    background: #EDECE6;
    border-radius: 99px;
    overflow: hidden;
    margin-top: 4px;
}
.score-bar-fill {
    height: 100%;
    border-radius: 99px;
    transition: width 0.6s ease;
}
.score-num {
    font-family: 'DM Mono', monospace;
    font-size: 13px;
    font-weight: 500;
    color: var(--ink);
}

/* match badge */
.match-badge {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    padding: 4px 10px;
    border-radius: 99px;
    font-family: 'DM Mono', monospace;
    font-size: 11px;
    font-weight: 500;
}
.match-high   { background: #D8F3DC; color: #1B4332; }
.match-medium { background: #FFF3CD; color: #856404; }
.match-low    { background: #FFE5D9; color: #9C3B1A; }

/* email cell */
.email-cell {
    font-family: 'DM Mono', monospace;
    font-size: 11px;
    color: #555;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}

/* ── Profile modal overlay (pure CSS, toggled via Streamlit rerun) ── */
.modal-overlay {
    position: fixed; inset: 0;
    background: rgba(0,0,0,0.55);
    z-index: 9999;
    display: flex; align-items: center; justify-content: center;
}
.modal-card {
    background: #fff;
    border-radius: 20px;
    padding: 36px;
    width: min(560px, 92vw);
    box-shadow: 0 24px 64px rgba(0,0,0,0.22);
    position: relative;
}
.modal-header {
    display: flex;
    align-items: center;
    gap: 16px;
    margin-bottom: 24px;
}
.modal-avatar {
    width: 56px; height: 56px;
    border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    font-family: 'Syne', sans-serif;
    font-size: 22px;
    font-weight: 700;
    color: #fff;
}
.modal-name {
    font-family: 'Syne', sans-serif;
    font-size: 22px;
    font-weight: 800;
    color: var(--ink);
}
.modal-email {
    font-family: 'DM Mono', monospace;
    font-size: 12px;
    color: #888;
}
.modal-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 14px;
    margin-bottom: 20px;
}
.modal-stat {
    background: #F5F4EE;
    border-radius: 12px;
    padding: 14px 16px;
}
.modal-stat .ms-label {
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    color: #888;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 4px;
}
.modal-stat .ms-value {
    font-family: 'Syne', sans-serif;
    font-size: 20px;
    font-weight: 700;
    color: var(--ink);
}
.modal-file-row {
    display: flex;
    align-items: center;
    gap: 10px;
    background: #F5F4EE;
    border-radius: 12px;
    padding: 12px 16px;
    font-family: 'DM Mono', monospace;
    font-size: 12px;
    color: var(--ink);
}

/* ── Toolbar ── */
.toolbar {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 16px;
    flex-wrap: wrap;
}
.section-label {
    font-family: 'DM Mono', monospace;
    font-size: 11px;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #888;
    margin-bottom: 10px;
}

/* ── Empty state ── */
.empty-state {
    text-align: center;
    padding: 80px 32px;
    background: var(--card-bg);
    border-radius: 16px;
    border: 1.5px dashed var(--border);
}
.empty-icon { font-size: 48px; margin-bottom: 12px; }
.empty-title {
    font-family: 'Syne', sans-serif;
    font-size: 20px;
    font-weight: 700;
    color: var(--ink);
    margin-bottom: 6px;
}
.empty-sub {
    font-family: 'Inter', sans-serif;
    font-size: 14px;
    color: #888;
}

/* Streamlit overrides */
div[data-testid="stButton"] button {
    font-family: 'DM Mono', monospace !important;
    font-size: 12px !important;
}
</style>
""",
    unsafe_allow_html=True,
)

# ──────────────────────────────────────────────────────────────────────────────
# HELPERS
# ──────────────────────────────────────────────────────────────────────────────
AVATAR_COLORS = [
    "#2D6A4F", "#E76F51", "#264653", "#E9C46A",
    "#6D6875", "#457B9D", "#A8DADC", "#F4A261",
]


def avatar_color(name: str) -> str:
    return AVATAR_COLORS[hash(name) % len(AVATAR_COLORS)]


def initials(name: str) -> str:
    parts = name.strip().split()
    if len(parts) >= 2:
        return (parts[0][0] + parts[-1][0]).upper()
    return name[:2].upper() if name else "??"


def score_color(score: float) -> str:
    if score >= 75:
        return "#52B788"
    if score >= 50:
        return "#E9C46A"
    return "#E76F51"


def match_label(score: float):
    if score >= 75:
        return "match-high", "● High Match"
    if score >= 50:
        return "match-medium", "● Mid Match"
    return "match-low", "● Low Match"


def rank_class(rank: int) -> str:
    return {1: "rank-1", 2: "rank-2", 3: "rank-3"}.get(rank, "rank-n")


# ──────────────────────────────────────────────────────────────────────────────
# PDF EXPORT  (reportlab)
# ──────────────────────────────────────────────────────────────────────────────
def generate_pdf_report(records: list[dict]) -> bytes:
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.lib import colors
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.units import cm
        from reportlab.platypus import (
            SimpleDocTemplate, Paragraph, Spacer,
            Table, TableStyle, HRFlowable,
        )
        from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT

        buf = io.BytesIO()
        doc = SimpleDocTemplate(
            buf,
            pagesize=A4,
            leftMargin=2 * cm,
            rightMargin=2 * cm,
            topMargin=2.2 * cm,
            bottomMargin=2 * cm,
        )

        INK   = colors.HexColor("#1A1A18")
        GREEN = colors.HexColor("#2D6A4F")
        CREAM = colors.HexColor("#F5F4EE")
        RED   = colors.HexColor("#E76F51")
        AMBER = colors.HexColor("#E9C46A")
        LGRAY = colors.HexColor("#EEEDE7")

        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            "Title2", parent=styles["Title"],
            fontName="Helvetica-Bold",
            fontSize=22, textColor=INK,
            spaceAfter=2,
        )
        sub_style = ParagraphStyle(
            "Sub", parent=styles["Normal"],
            fontName="Helvetica",
            fontSize=9, textColor=colors.HexColor("#888888"),
            spaceAfter=14,
        )
        normal = ParagraphStyle(
            "Body", parent=styles["Normal"],
            fontName="Helvetica",
            fontSize=10, textColor=INK,
        )

        story = []

        # Title block
        story.append(Paragraph("Candidate Ranking Report", title_style))
        story.append(Paragraph(
            f"HR Shortlisting  ·  Total candidates: {len(records)}", sub_style
        ))
        story.append(HRFlowable(width="100%", thickness=1,
                                color=colors.HexColor("#DDDDDD"), spaceAfter=16))

        # Summary stats
        avg = sum(r["final_score"] for r in records) / len(records) if records else 0
        top = max((r["final_score"] for r in records), default=0)
        shortlisted = sum(1 for r in records if r["final_score"] >= 75)

        stat_data = [
            ["Total Candidates", "Shortlisted (≥75%)", "Avg Score", "Top Score"],
            [
                str(len(records)),
                str(shortlisted),
                f"{avg:.1f}%",
                f"{top:.1f}%",
            ],
        ]
        stat_table = Table(stat_data, colWidths=[4.2 * cm] * 4)
        stat_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), GREEN),
            ("TEXTCOLOR",  (0, 0), (-1, 0), colors.white),
            ("FONTNAME",   (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE",   (0, 0), (-1, 0), 8),
            ("BACKGROUND", (0, 1), (-1, 1), CREAM),
            ("FONTNAME",   (0, 1), (-1, 1), "Helvetica-Bold"),
            ("FONTSIZE",   (0, 1), (-1, 1), 14),
            ("TEXTCOLOR",  (0, 1), (-1, 1), INK),
            ("ALIGN",      (0, 0), (-1, -1), "CENTER"),
            ("VALIGN",     (0, 0), (-1, -1), "MIDDLE"),
            ("ROWBACKGROUNDS", (0, 0), (-1, -1), [None]),
            ("BOX",        (0, 0), (-1, -1), 0.5, colors.HexColor("#CCCCCC")),
            ("INNERGRID",  (0, 0), (-1, -1), 0.5, colors.HexColor("#CCCCCC")),
            ("TOPPADDING",  (0, 0), (-1, -1), 10),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
        ]))
        story.append(stat_table)
        story.append(Spacer(1, 20))

        # Main table
        header = ["#", "Candidate Name", "Email", "Score", "Match", "Resume File"]
        rows = [header]
        for i, r in enumerate(records, 1):
            score = r["final_score"]
            if score >= 75:
                match = "High Match"
            elif score >= 50:
                match = "Mid Match"
            else:
                match = "Low Match"
            rows.append([
                str(i),
                r.get("candidate_name") or r.get("display_label") or "—",
                r.get("email", "—"),
                f"{score:.1f}%",
                match,
                r.get("resume_file", "—"),
            ])

        col_w = [1 * cm, 4.5 * cm, 4.8 * cm, 1.8 * cm, 2.4 * cm, 3.6 * cm]
        tbl = Table(rows, colWidths=col_w, repeatRows=1)

        ts = TableStyle([
            # Header
            ("BACKGROUND",  (0, 0), (-1, 0), INK),
            ("TEXTCOLOR",   (0, 0), (-1, 0), colors.white),
            ("FONTNAME",    (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE",    (0, 0), (-1, 0), 8),
            ("ALIGN",       (0, 0), (-1, 0), "CENTER"),
            # Body
            ("FONTNAME",    (0, 1), (-1, -1), "Helvetica"),
            ("FONTSIZE",    (0, 1), (-1, -1), 8),
            ("TEXTCOLOR",   (0, 1), (-1, -1), INK),
            ("ALIGN",       (0, 1), (0, -1), "CENTER"),
            ("ALIGN",       (3, 1), (3, -1), "CENTER"),
            ("ALIGN",       (4, 1), (4, -1), "CENTER"),
            ("VALIGN",      (0, 0), (-1, -1), "MIDDLE"),
            ("TOPPADDING",  (0, 0), (-1, -1), 8),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ("LEFTPADDING", (0, 0), (-1, -1), 8),
            ("RIGHTPADDING", (0, 0), (-1, -1), 8),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LGRAY]),
            ("BOX",         (0, 0), (-1, -1), 0.5, colors.HexColor("#CCCCCC")),
            ("LINEBELOW",   (0, 0), (-1, 0), 0.5, colors.HexColor("#CCCCCC")),
        ])
        # Colour score cells
        for i, r in enumerate(records, 1):
            score = r["final_score"]
            c = GREEN if score >= 75 else (colors.HexColor("#B8860B") if score >= 50 else RED)
            ts.add("TEXTCOLOR", (3, i), (3, i), c)
            ts.add("FONTNAME",  (3, i), (3, i), "Helvetica-Bold")

        tbl.setStyle(ts)
        story.append(tbl)

        story.append(Spacer(1, 24))
        story.append(HRFlowable(width="100%", thickness=0.5,
                                color=colors.HexColor("#DDDDDD"), spaceAfter=6))
        story.append(Paragraph(
            "Generated by HR Shortlisting Assistant  ·  Powered by AI",
            ParagraphStyle("foot", parent=styles["Normal"],
                           fontName="Helvetica", fontSize=8,
                           textColor=colors.HexColor("#AAAAAA"),
                           alignment=TA_CENTER),
        ))

        doc.build(story)
        return buf.getvalue()

    except ImportError:
        # Fallback: plain-text "PDF" if reportlab is missing
        lines = ["CANDIDATE RANKING REPORT", "=" * 60, ""]
        for i, r in enumerate(records, 1):
            lines.append(
                f"{i:>2}. {r.get('candidate_name','?'):<30} "
                f"{r['final_score']:>6.1f}%  "
                f"{r.get('email','')}"
            )
        return "\n".join(lines).encode()


# ──────────────────────────────────────────────────────────────────────────────
# SESSION STATE
# ──────────────────────────────────────────────────────────────────────────────
if "profile_idx" not in st.session_state:
    st.session_state.profile_idx = None
if "sort_by" not in st.session_state:
    st.session_state.sort_by = "Score ↓"
if "filter_match" not in st.session_state:
    st.session_state.filter_match = "All"
if "search_q" not in st.session_state:
    st.session_state.search_q = ""

# ──────────────────────────────────────────────────────────────────────────────
# LOAD DATA
# ──────────────────────────────────────────────────────────────────────────────
records: list[dict] = load_scores()

# Sort & filter
def apply_filters(recs):
    q = st.session_state.search_q.lower()
    if q:
        recs = [r for r in recs if q in (r.get("candidate_name") or "").lower()
                or q in (r.get("email") or "").lower()]
    fm = st.session_state.filter_match
    if fm == "High (≥75%)":
        recs = [r for r in recs if r["final_score"] >= 75]
    elif fm == "Mid (50–74%)":
        recs = [r for r in recs if 50 <= r["final_score"] < 75]
    elif fm == "Low (<50%)":
        recs = [r for r in recs if r["final_score"] < 50]
    sb = st.session_state.sort_by
    if sb == "Score ↓":
        recs = sorted(recs, key=lambda r: r["final_score"], reverse=True)
    elif sb == "Score ↑":
        recs = sorted(recs, key=lambda r: r["final_score"])
    elif sb == "Name A→Z":
        recs = sorted(recs, key=lambda r: (r.get("candidate_name") or "").lower())
    return recs

# ──────────────────────────────────────────────────────────────────────────────
# HERO
# ──────────────────────────────────────────────────────────────────────────────
total      = len(records)
shortlisted = sum(1 for r in records if r["final_score"] >= 75)
avg_score  = (sum(r["final_score"] for r in records) / total) if total else 0
top_score  = max((r["final_score"] for r in records), default=0)

st.markdown(
    f"""
<div class="res-hero">
  <div class="res-hero-left">
    <h1>Candidate Results</h1>
    <p>◈ &nbsp; HR Shortlisting Assistant — Ranked by AI Semantic Score</p>
  </div>
  <div class="res-stat-chips">
    <div class="res-stat-chip">
      <span class="val">{total}</span>
      <span class="lbl">Total</span>
    </div>
    <div class="res-stat-chip">
      <span class="val">{shortlisted}</span>
      <span class="lbl">Shortlisted</span>
    </div>
    <div class="res-stat-chip">
      <span class="val">{avg_score:.0f}%</span>
      <span class="lbl">Avg Score</span>
    </div>
    <div class="res-stat-chip">
      <span class="val">{top_score:.0f}%</span>
      <span class="lbl">Top Score</span>
    </div>
  </div>
</div>
""",
    unsafe_allow_html=True,
)

# ──────────────────────────────────────────────────────────────────────────────
# EMPTY STATE
# ──────────────────────────────────────────────────────────────────────────────
if not records:
    st.markdown(
        """
<div class="empty-state">
  <div class="empty-icon">📭</div>
  <div class="empty-title">No results yet</div>
  <div class="empty-sub">Upload a Job Description and Resumes on the Upload page to get started.</div>
</div>
""",
        unsafe_allow_html=True,
    )
    st.page_link("app.py", label="← Go to Upload", icon="📤")
    st.stop()

# ──────────────────────────────────────────────────────────────────────────────
# TOOLBAR  (search · filter · sort · export)
# ──────────────────────────────────────────────────────────────────────────────
c1, c2, c3, c4 = st.columns([3, 2, 2, 1.5])
with c1:
    st.text_input(
        "Search",
        placeholder="🔍  Search candidate name or email…",
        label_visibility="collapsed",
        key="search_q",
    )
with c2:
    st.selectbox(
        "Filter",
        ["All", "High (≥75%)", "Mid (50–74%)", "Low (<50%)"],
        label_visibility="collapsed",
        key="filter_match",
    )
with c3:
    st.selectbox(
        "Sort",
        ["Score ↓", "Score ↑", "Name A→Z"],
        label_visibility="collapsed",
        key="sort_by",
    )
with c4:
    pdf_bytes = generate_pdf_report(records)
    st.download_button(
        label="⬇ Export PDF",
        data=pdf_bytes,
        file_name="candidate_ranking_report.pdf",
        mime="application/pdf",
        use_container_width=True,
    )

# ──────────────────────────────────────────────────────────────────────────────
# TABLE
# ──────────────────────────────────────────────────────────────────────────────
filtered = apply_filters(records)

# Build ranked list (rank = position in original score-sorted list)
score_sorted = sorted(records, key=lambda r: r["final_score"], reverse=True)
rank_map = {r.get("candidate_id", r.get("resume_file", i)): i + 1
            for i, r in enumerate(score_sorted)}


def get_rank(r):
    key = r.get("candidate_id", r.get("resume_file"))
    return rank_map.get(key, 99)


st.markdown('<div class="section-label">Ranked Candidates</div>', unsafe_allow_html=True)

# Table header
st.markdown(
    """
<div class="table-card">
<div class="table-header">
  <span>#</span>
  <span>Candidate</span>
  <span>Score</span>
  <span>Match</span>
  <span>Email</span>
  <span style="text-align:right">Actions</span>
</div>
""",
    unsafe_allow_html=True,
)

# Table rows — we render the non-interactive parts as HTML and
# put the Streamlit buttons in a separate column outside the card
# because Streamlit cannot render buttons inside st.markdown HTML.
st.markdown("</div>", unsafe_allow_html=True)

# Re-render as a proper Streamlit layout so buttons work
with st.container():
    # Re-open styled card
    st.markdown('<div class="table-card">', unsafe_allow_html=True)

    # Header row
    st.markdown(
        """
<div class="table-header">
  <span>#</span>
  <span>Candidate</span>
  <span>Score</span>
  <span>Match</span>
  <span>Email</span>
  <span style="text-align:right">Profile</span>
</div>
""",
        unsafe_allow_html=True,
    )

    for row_data in filtered:
        rank   = get_rank(row_data)
        name   = row_data.get("candidate_name") or row_data.get("display_label") or "Unknown"
        email  = row_data.get("email", "—")
        score  = row_data["final_score"]
        rfile  = row_data.get("resume_file", "—")
        rc     = rank_class(rank)
        inits  = initials(name)
        acolor = avatar_color(name)
        scolor = score_color(score)
        mcls, mlbl = match_label(score)
        bar_pct = score

        col_rank, col_cand, col_score, col_match, col_email, col_btn = st.columns(
            [0.5, 3, 2, 2, 2.5, 1.2]
        )
        with col_rank:
            st.markdown(
                f'<div style="padding:12px 0;">'
                f'<div class="rank-badge {rc}">{rank}</div></div>',
                unsafe_allow_html=True,
            )
        with col_cand:
            st.markdown(
                f"""
<div class="cand-cell" style="padding:10px 0;">
  <div class="avatar" style="background:{acolor};">{inits}</div>
  <div class="cand-info">
    <div class="cand-name">{name}</div>
    <div class="cand-file">📄 {rfile}</div>
  </div>
</div>""",
                unsafe_allow_html=True,
            )
        with col_score:
            st.markdown(
                f"""
<div style="padding:12px 0;">
  <div class="score-num" style="color:{scolor};">{score:.1f}%</div>
  <div class="score-bar-bg">
    <div class="score-bar-fill" style="width:{bar_pct}%;background:{scolor};"></div>
  </div>
</div>""",
                unsafe_allow_html=True,
            )
        with col_match:
            st.markdown(
                f'<div style="padding:12px 0;">'
                f'<span class="match-badge {mcls}">{mlbl}</span></div>',
                unsafe_allow_html=True,
            )
        with col_email:
            st.markdown(
                f'<div class="email-cell" style="padding:14px 0;">{email}</div>',
                unsafe_allow_html=True,
            )
        with col_btn:
            cid = row_data.get("candidate_id", rfile)
            if st.button("👤 View", key=f"profile_{cid}_{rank}"):
                st.session_state.profile_idx = cid
                st.session_state.profile_data = row_data

        st.markdown('<hr style="margin:0;border-color:#F0EFE9;">', unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)  # close table-card

if not filtered:
    st.info("No candidates match the current filter / search.")

# ──────────────────────────────────────────────────────────────────────────────
# PROFILE MODAL (shown when a row's View button was clicked)
# ──────────────────────────────────────────────────────────────────────────────
if st.session_state.profile_idx is not None:
    pd_data = st.session_state.get("profile_data", {})
    name    = pd_data.get("candidate_name") or pd_data.get("display_label") or "Unknown"
    email   = pd_data.get("email", "—")
    score   = pd_data.get("final_score", 0)
    rfile   = pd_data.get("resume_file", "—")
    inits   = initials(name)
    acolor  = avatar_color(name)
    scolor  = score_color(score)
    mcls, mlbl = match_label(score)
    rank    = get_rank(pd_data)

    # Full-name display always from stored field
    full_name = name

    st.markdown("---")
    st.markdown(
        f"""
<div style="
    background:#fff;
    border:1.5px solid #E8E7E1;
    border-radius:20px;
    padding:32px 36px;
    margin-top:8px;
    box-shadow:0 8px 32px rgba(0,0,0,0.10);
    max-width:640px;
">
  <div class="modal-header">
    <div class="modal-avatar" style="background:{acolor};">{inits}</div>
    <div>
      <div class="modal-name">{full_name}</div>
      <div class="modal-email">{email}</div>
    </div>
  </div>
  <div class="modal-grid">
    <div class="modal-stat">
      <div class="ms-label">Final Score</div>
      <div class="ms-value" style="color:{scolor};">{score:.1f}%</div>
    </div>
    <div class="modal-stat">
      <div class="ms-label">Rank</div>
      <div class="ms-value">#{rank}</div>
    </div>
    <div class="modal-stat">
      <div class="ms-label">Match Level</div>
      <div class="ms-value" style="font-size:14px;padding-top:4px;">
        <span class="match-badge {mcls}">{mlbl}</span>
      </div>
    </div>
    <div class="modal-stat">
      <div class="ms-label">Candidate ID</div>
      <div class="ms-value" style="font-family:'DM Mono',monospace;font-size:14px;">
        {pd_data.get("candidate_id","—")}
      </div>
    </div>
  </div>
  <div class="modal-file-row">
    📄 &nbsp; <strong>Resume:</strong> &nbsp; {rfile}
  </div>
</div>
""",
        unsafe_allow_html=True,
    )

    if st.button("✕  Close Profile", key="close_profile"):
        st.session_state.profile_idx = None
        st.session_state.profile_data = {}
        st.rerun()

# ──────────────────────────────────────────────────────────────────────────────
# NAV BACK
# ──────────────────────────────────────────────────────────────────────────────
st.markdown("<div style='margin-top:32px;'></div>", unsafe_allow_html=True)
st.page_link("app.py", label="← Upload New Batch", icon="📤")