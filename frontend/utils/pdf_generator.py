"""
frontend/utils/pdf_generator.py

Generates a polished PDF ranking report using ReportLab.
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
from datetime import datetime


# ── Colors ─────────────────────────────────────────────────────────────────────
INK      = colors.HexColor("#1A1A18")
MUTED    = colors.HexColor("#6B6B66")
BG_PAGE  = colors.HexColor("#F7F6F2")
WHITE    = colors.white
GREEN    = colors.HexColor("#2D6A4F")
GREEN_BG = colors.HexColor("#EAF5EE")
AMBER    = colors.HexColor("#92520B")
AMBER_BG = colors.HexColor("#FDF3E0")
BLUE     = colors.HexColor("#185FA5")
BLUE_BG  = colors.HexColor("#EAF1FB")
RULE     = colors.HexColor("#E0DFD8")


def _badge_color(score: float):
    if score >= 85:
        return GREEN, GREEN_BG, "TOP MATCH"
    elif score >= 70:
        return GREEN, GREEN_BG, "STRONG FIT"
    elif score >= 55:
        return AMBER, AMBER_BG, "PARTIAL FIT"
    else:
        return BLUE, BLUE_BG, "LOW MATCH"


def generate_pdf_report(candidates: list[dict], output_path: str) -> str:
    """
    Build a ranked candidate report PDF and write it to output_path.
    candidates: list of dicts with keys candidate_name, email, final_score, etc.
    Returns output_path.
    """

    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        leftMargin=20 * mm,
        rightMargin=20 * mm,
        topMargin=18 * mm,
        bottomMargin=18 * mm,
        title="Candidate Ranking Report",
        author="HR Resume Shortlisting Agent",
    )

    W = A4[0] - 40 * mm   # usable width

    # ── Styles ──────────────────────────────────────────────────────────────────
    mono = "Courier"

    s_badge = ParagraphStyle("badge",
        fontName=mono, fontSize=7, textColor=WHITE,
        leading=10, alignment=TA_CENTER)

    s_rank = ParagraphStyle("rank",
        fontName=mono, fontSize=18, textColor=MUTED,
        leading=22, alignment=TA_RIGHT)

    s_name = ParagraphStyle("name",
        fontName="Helvetica-Bold", fontSize=11, textColor=INK,
        leading=14, alignment=TA_LEFT)

    s_email = ParagraphStyle("email",
        fontName=mono, fontSize=8, textColor=MUTED,
        leading=11, alignment=TA_LEFT)

    s_score = ParagraphStyle("score",
        fontName=mono, fontSize=22, textColor=INK,
        leading=26, alignment=TA_RIGHT)

    s_title = ParagraphStyle("title",
        fontName="Helvetica-Bold", fontSize=28, textColor=INK,
        leading=32, alignment=TA_LEFT, spaceAfter=2)

    s_sub = ParagraphStyle("sub",
        fontName=mono, fontSize=9, textColor=MUTED,
        leading=13, alignment=TA_LEFT, spaceAfter=0)

    s_footer = ParagraphStyle("footer",
        fontName=mono, fontSize=8, textColor=MUTED,
        alignment=TA_CENTER)

    # ── Header ──────────────────────────────────────────────────────────────────
    story = []

    story.append(Paragraph("RESUME SHORTLISTING REPORT", ParagraphStyle(
        "eyebrow", fontName=mono, fontSize=8, textColor=MUTED,
        leading=11, alignment=TA_LEFT, spaceAfter=8, letterSpacing=1.2)))

    story.append(Paragraph("Candidate<br/>Ranking", s_title))
    story.append(Spacer(1, 2))

    now = datetime.now().strftime("%d %B %Y  ·  %H:%M")
    story.append(Paragraph(
        f"Generated {now}  ·  {len(candidates)} candidates evaluated", s_sub))

    story.append(Spacer(1, 4 * mm))
    story.append(HRFlowable(width="100%", thickness=0.5, color=RULE, spaceAfter=6 * mm))

    # ── Candidate rows ───────────────────────────────────────────────────────────
    sorted_candidates = sorted(candidates, key=lambda x: float(x.get("final_score", 0)), reverse=True)

    for i, c in enumerate(sorted_candidates):
        rank      = i + 1
        name      = str(c.get("candidate_name", "—"))
        email     = str(c.get("email", "—"))
        score     = float(c.get("final_score", 0))
        txt_color, bg_color, badge_text = _badge_color(score)

        rank_str  = str(rank).zfill(2)
        score_str = f"{int(score)}%"

        # Badge cell
        badge_para = Paragraph(
            f'<font color="{txt_color.hexval()}"><b>{badge_text}</b></font>',
            ParagraphStyle("badge2", fontName=mono, fontSize=7,
                           textColor=txt_color, leading=10, alignment=TA_CENTER)
        )

        # Score bar (simple rect approximated via table)
        bar_pct = score / 100.0
        bar_w_full = 38 * mm

        row_data = [[
            Paragraph(f'<font color="#C0BFB8">{rank_str}</font>' if rank > 1
                      else f'<b>{rank_str}</b>', s_rank),
            [Paragraph(name, s_name), Spacer(1, 2), Paragraph(email, s_email)],
            badge_para,
            Paragraph(score_str, s_score),
        ]]

        col_widths = [12 * mm, W - 12*mm - 28*mm - 25*mm, 28*mm, 25*mm]

        row_table = Table(row_data, colWidths=col_widths)
        row_table.setStyle(TableStyle([
            ("VALIGN",        (0, 0), (-1, -1), "MIDDLE"),
            ("LEFTPADDING",   (0, 0), (-1, -1), 0),
            ("RIGHTPADDING",  (0, 0), (-1, -1), 0),
            ("TOPPADDING",    (0, 0), (-1, -1), 8),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ("ALIGN",         (2, 0), (2, 0), "CENTER"),
            # badge background
            ("BACKGROUND",    (2, 0), (2, 0), bg_color),
            ("ROUNDEDCORNERS",(2, 0), (2, 0), [3, 3, 3, 3]),
        ]))

        # Wrap row in outer table for card styling
        card_data = [[row_table]]
        card = Table(card_data, colWidths=[W])
        card.setStyle(TableStyle([
            ("BACKGROUND",    (0, 0), (-1, -1), WHITE),
            ("BOX",           (0, 0), (-1, -1), 0.5, RULE),
            ("ROUNDEDCORNERS",(0, 0), (-1, -1), [6, 6, 6, 6]),
            ("LEFTPADDING",   (0, 0), (-1, -1), 8),
            ("RIGHTPADDING",  (0, 0), (-1, -1), 8),
            ("TOPPADDING",    (0, 0), (-1, -1), 0),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
        ]))

        story.append(card)
        story.append(Spacer(1, 2 * mm))

    # ── Footer ──────────────────────────────────────────────────────────────────
    story.append(Spacer(1, 8 * mm))
    story.append(HRFlowable(width="100%", thickness=0.5, color=RULE, spaceAfter=4 * mm))
    story.append(Paragraph(
        "Generated by HR Resume Shortlisting Agent  ·  Confidential",
        s_footer))

    doc.build(story)
    return output_path
