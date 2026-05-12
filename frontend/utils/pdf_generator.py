"""
frontend/utils/pdf_generator.py

Generates a simple PDF ranking report using ReportLab.
"""

from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import HRFlowable, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


INK = colors.HexColor("#111827")
MUTED = colors.HexColor("#6B7280")
RULE = colors.HexColor("#E5E7EB")
WHITE = colors.white
GREEN = colors.HexColor("#166534")
GREEN_BG = colors.HexColor("#DCFCE7")
AMBER = colors.HexColor("#92400E")
AMBER_BG = colors.HexColor("#FEF3C7")
RED = colors.HexColor("#991B1B")
RED_BG = colors.HexColor("#FEE2E2")


def _score_to_ten(score: float) -> float:
    try:
        value = float(score)
    except (TypeError, ValueError):
        return 0.0
    return round(value * 10, 1) if value <= 1 else round(value, 1)


def _recommendation(score: float) -> tuple[str, colors.Color, colors.Color]:
    if score >= 7.5:
        return "Hire", GREEN, GREEN_BG
    if score >= 5.5:
        return "Review", AMBER, AMBER_BG
    return "No Hire", RED, RED_BG


def generate_pdf_report(candidates: list[dict], output_path: str) -> str:
    """Build a simple ranked candidate table PDF and write it to output_path."""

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

    story = []

    s_title = ParagraphStyle(
        "title",
        fontName="Helvetica-Bold",
        fontSize=28,
        textColor=INK,
        leading=32,
        alignment=TA_LEFT,
        spaceAfter=2,
    )
    s_sub = ParagraphStyle(
        "sub",
        fontName="Courier",
        fontSize=9,
        textColor=MUTED,
        leading=13,
        alignment=TA_LEFT,
        spaceAfter=0,
    )
    s_head = ParagraphStyle(
        "head",
        fontName="Helvetica-Bold",
        fontSize=9,
        textColor=INK,
        leading=11,
        alignment=TA_LEFT,
    )
    s_cell = ParagraphStyle(
        "cell",
        fontName="Helvetica",
        fontSize=9,
        textColor=INK,
        leading=11,
        alignment=TA_LEFT,
    )
    s_center = ParagraphStyle(
        "center",
        fontName="Helvetica",
        fontSize=9,
        textColor=INK,
        leading=11,
        alignment=TA_CENTER,
    )

    story.append(Paragraph("RESUME SHORTLISTING REPORT", ParagraphStyle(
        "eyebrow",
        fontName="Courier",
        fontSize=8,
        textColor=MUTED,
        leading=11,
        alignment=TA_LEFT,
        spaceAfter=8,
    )))
    story.append(Paragraph("Candidate Ranking", s_title))
    story.append(Spacer(1, 2))

    now = datetime.now().strftime("%d %B %Y  ·  %H:%M")
    story.append(Paragraph(f"Generated {now}  ·  {len(candidates)} candidates evaluated", s_sub))
    story.append(Spacer(1, 4 * mm))
    story.append(HRFlowable(width="100%", thickness=0.5, color=RULE, spaceAfter=6 * mm))

    table_data = [[
        Paragraph("#", s_head),
        Paragraph("Name", s_head),
        Paragraph("Mobile No.", s_head),
        Paragraph("Email", s_head),
        Paragraph("Score / 10", s_head),
        Paragraph("Final Recommendation", s_head),
    ]]

    sorted_candidates = sorted(candidates, key=lambda x: float(x.get("final_score", 0)), reverse=True)
    for index, candidate in enumerate(sorted_candidates, start=1):
        raw_score = float(candidate.get("final_score", 0) or 0)
        score = _score_to_ten(raw_score)
        recommendation, rec_color, rec_bg = _recommendation(score)
        table_data.append([
            Paragraph(f"{index:02d}", s_center),
            Paragraph(str(candidate.get("candidate_name", "—")), s_cell),
            Paragraph(str(candidate.get("phone", "—") or "—"), s_cell),
            Paragraph(str(candidate.get("email", "—") or "—"), s_cell),
            Paragraph(f"{score:.1f}/10", s_center),
            Paragraph(recommendation, ParagraphStyle(
                "rec",
                fontName="Helvetica-Bold",
                fontSize=9,
                textColor=rec_color,
                leading=11,
                alignment=TA_CENTER,
            )),
        ])

    table = Table(table_data, colWidths=[10 * mm, 34 * mm, 28 * mm, 52 * mm, 16 * mm, 30 * mm])
    table_style = TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#F3F4F6")),
        ("TEXTCOLOR", (0, 0), (-1, 0), INK),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("LEADING", (0, 0), (-1, -1), 11),
        ("ALIGN", (0, 0), (-1, -1), "LEFT"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BOX", (0, 0), (-1, -1), 0.5, RULE),
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ])

    for row_index, candidate in enumerate(sorted_candidates, start=1):
        score = _score_to_ten(float(candidate.get("final_score", 0) or 0))
        _, _, rec_bg = _recommendation(score)
        table_style.add("BACKGROUND", (5, row_index), (5, row_index), rec_bg)

    table.setStyle(table_style)
    story.append(table)

    # Add Dimension Breakdown
    story.append(Spacer(1, 8 * mm))
    story.append(HRFlowable(width="100%", thickness=0.5, color=RULE, spaceAfter=6 * mm))
    story.append(Paragraph("Scoring Breakdown by Dimension", s_title))
    story.append(Spacer(1, 2))
    story.append(Paragraph("Detailed scores for Skills (30%), Experience (25%), Education (15%), Projects (20%), and Communication (10%)", s_sub))
    story.append(Spacer(1, 4 * mm))

    # Build dimension breakdown table
    dimension_table_data = [[
        Paragraph("Rank", s_head),
        Paragraph("Name", s_head),
        Paragraph("Skills", s_head),
        Paragraph("Exp.", s_head),
        Paragraph("Edu.", s_head),
        Paragraph("Proj.", s_head),
        Paragraph("Comm.", s_head),
    ]]

    for index, candidate in enumerate(sorted_candidates, start=1):
        skills = float(candidate.get("skills_score", 0) or 0)
        experience = float(candidate.get("experience_score", 0) or 0)
        education = float(candidate.get("education_score", 0) or 0)
        projects = float(candidate.get("projects_score", 0) or 0)
        communication = float(candidate.get("communication_score", 0) or 0)
        
        dimension_table_data.append([
            Paragraph(f"{index:02d}", s_center),
            Paragraph(str(candidate.get("candidate_name", "—")), s_cell),
            Paragraph(f"{skills:.1f}", s_center),
            Paragraph(f"{experience:.1f}", s_center),
            Paragraph(f"{education:.1f}", s_center),
            Paragraph(f"{projects:.1f}", s_center),
            Paragraph(f"{communication:.1f}", s_center),
        ])

    dimension_table = Table(dimension_table_data, colWidths=[10 * mm, 36 * mm, 18 * mm, 18 * mm, 18 * mm, 18 * mm, 18 * mm])
    dimension_table_style = TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#F3F4F6")),
        ("TEXTCOLOR", (0, 0), (-1, 0), INK),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("LEADING", (0, 0), (-1, -1), 10),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BOX", (0, 0), (-1, -1), 0.5, RULE),
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ])
    dimension_table.setStyle(dimension_table_style)
    story.append(dimension_table)

    story.append(Spacer(1, 8 * mm))
    story.append(HRFlowable(width="100%", thickness=0.5, color=RULE, spaceAfter=4 * mm))
    story.append(Paragraph("Generated by HR Resume Shortlisting Agent  ·  Confidential", ParagraphStyle(
        "footer",
        fontName="Courier",
        fontSize=8,
        textColor=MUTED,
        alignment=TA_CENTER,
    )))

    doc.build(story)
    return output_path
