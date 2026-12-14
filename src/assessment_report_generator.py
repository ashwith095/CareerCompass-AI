
from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import (
    getSampleStyleSheet,
    ParagraphStyle
)
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    HRFlowable,
    Table,
    TableStyle
)


NAVY = colors.HexColor("#14213D")
BLUE = colors.HexColor("#2563EB")
LIGHT_BLUE = colors.HexColor("#DBEAFE")
GREY = colors.HexColor("#64748B")


def generate_assessment_pdf(
    resume_skills,
    match_results,
    roadmap,
    completed_topics,
    total_topics,
    percentage,
    career_recommendations="",
    career_readiness_score=None,
    readiness_components=None
):
    """
    Generate a consolidated career assessment PDF.

    Includes:
    - Resume skills analysis
    - Job match analysis
    - Career readiness score
    - Learning roadmap
    - Learning progress
    - Career recommendations

    Returns PDF content as bytes.
    """

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=20 * mm,
        leftMargin=20 * mm,
        topMargin=23 * mm,
        bottomMargin=24 * mm,
        title="CareerCompass AI Career Readiness Assessment",
        author="CareerCompass AI"
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "AssessmentTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=24,
        leading=30,
        textColor=BLUE,
        alignment=TA_CENTER,
        spaceAfter=8
    )

    subtitle_style = ParagraphStyle(
        "AssessmentSubtitle",
        parent=styles["Normal"],
        fontSize=10,
        leading=15,
        textColor=GREY,
        alignment=TA_CENTER,
        spaceAfter=18
    )

    heading_style = ParagraphStyle(
        "AssessmentHeading",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=13,
        leading=18,
        textColor=BLUE,
        spaceBefore=13,
        spaceAfter=7
    )

    body_style = ParagraphStyle(
        "AssessmentBody",
        parent=styles["BodyText"],
        fontSize=9.5,
        leading=14,
        textColor=NAVY,
        spaceAfter=5
    )

    score_style = ParagraphStyle(
        "ReadinessScore",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=23,
        leading=28,
        textColor=BLUE,
        alignment=TA_CENTER,
        spaceAfter=8
    )

    story = []

    # --------------------------------------------------
    # REPORT TITLE
    # --------------------------------------------------

    story.append(Spacer(1, 10 * mm))

    story.append(
        Paragraph("CAREERCOMPASS AI", title_style)
    )

    story.append(
        Paragraph(
            "COMPREHENSIVE CAREER READINESS ASSESSMENT",
            subtitle_style
        )
    )

    story.append(
        HRFlowable(
            width="100%",
            thickness=2,
            color=BLUE,
            spaceAfter=15
        )
    )

    # --------------------------------------------------
    # RESUME SKILLS
    # --------------------------------------------------

    story.append(
        Paragraph("01 | RESUME SKILLS ANALYSIS", heading_style)
    )

    skills = resume_skills or []

    story.append(
        Paragraph(
            f"<b>Total recognized skills:</b> {len(skills)}",
            body_style
        )
    )

    if skills:

        for skill in skills:
            story.append(
                Paragraph(
                    f"• {escape(str(skill))}",
                    body_style
                )
            )

    else:

        story.append(
            Paragraph(
                "No resume skills are available. "
                "Analyze a resume to populate this section.",
                body_style
            )
        )

    # --------------------------------------------------
    # JOB MATCH ANALYSIS
    # --------------------------------------------------

    story.append(
        Paragraph("02 | JOB MATCH ANALYSIS", heading_style)
    )

    if match_results:

        score = match_results.get("match_score", 0)

        story.append(
            Paragraph(
                f"<b>Job Match Score:</b> {score}%",
                body_style
            )
        )

        story.append(
            Paragraph("<b>Matched Skills:</b>", body_style)
        )

        matched = match_results.get("matched_skills", [])

        story.append(
            Paragraph(
                escape(", ".join(matched) if matched else "None"),
                body_style
            )
        )

        story.append(
            Paragraph("<b>Missing Skills:</b>", body_style)
        )

        missing = match_results.get("missing_skills", [])

        story.append(
            Paragraph(
                escape(", ".join(missing) if missing else "None"),
                body_style
            )
        )

    else:

        story.append(
            Paragraph(
                "Job matching has not been completed yet.",
                body_style
            )
        )

    # --------------------------------------------------
    # CAREER READINESS SCORE
    # --------------------------------------------------

    story.append(
        Paragraph("03 | CAREER READINESS SCORE", heading_style)
    )

    if career_readiness_score is not None:

        score = max(
            0,
            min(float(career_readiness_score), 100)
        )

        story.append(
            Paragraph(
                f"{score:.0f} / 100",
                score_style
            )
        )

        story.append(
            Paragraph(
                "<b>Overall Career Readiness Score</b>",
                subtitle_style
            )
        )

        story.append(
            Paragraph(
                "This project-defined score combines resume skills, "
                "job matching, learning progress and skill development.",
                body_style
            )
        )

        components = readiness_components or {}

        component_details = [
            ["Component", "Score", "Weight"],
            ["Resume Skills", f"{components.get('resume_score', 0)}%", "20%"],
            ["Job Match", f"{components.get('job_score', 0)}%", "40%"],
            ["Learning Progress", f"{components.get('learning_score', 0)}%", "25%"],
            ["Skill Development", f"{components.get('development_score', 0)}%", "15%"]
        ]

        score_table = Table(
            component_details,
            colWidths=[85 * mm, 35 * mm, 35 * mm]
        )

        score_table.setStyle(
            TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), NAVY),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
                ("FONTSIZE", (0, 0), (-1, -1), 9),
                ("TEXTCOLOR", (0, 1), (-1, -1), NAVY),
                ("BACKGROUND", (0, 1), (-1, -1), LIGHT_BLUE),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.white),
                ("ALIGN", (1, 0), (-1, -1), "CENTER"),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8)
            ])
        )

        story.append(score_table)

    else:

        story.append(
            Paragraph(
                "Career readiness score has not been supplied to "
                "the PDF generator yet.",
                body_style
            )
        )

    # --------------------------------------------------
    # LEARNING ROADMAP
    # --------------------------------------------------

    story.append(
        Paragraph("04 | PERSONALIZED LEARNING ROADMAP", heading_style)
    )

    if roadmap:

        for item in roadmap:

            skill = escape(str(item.get("skill", "Unknown")))
            level = escape(str(item.get("level", "Beginner")))

            story.append(
                Paragraph(
                    f"<b>{skill}</b> — {level}",
                    body_style
                )
            )

            for topic in item.get("topics", []):

                story.append(
                    Paragraph(
                        f"• {escape(str(topic))}",
                        body_style
                    )
                )

    else:

        story.append(
            Paragraph(
                "No learning roadmap is currently available.",
                body_style
            )
        )

    # --------------------------------------------------
    # LEARNING PROGRESS
    # --------------------------------------------------

    story.append(
        Paragraph("05 | LEARNING PROGRESS", heading_style)
    )

    story.append(
        Paragraph(
            f"<b>Completed Topics:</b> {completed_topics} of {total_topics}",
            body_style
        )
    )

    story.append(
        Paragraph(
            f"<b>Overall Progress:</b> {percentage}%",
            body_style
        )
    )

    # --------------------------------------------------
    # CAREER RECOMMENDATIONS
    # --------------------------------------------------

    story.append(
        Paragraph("06 | AI CAREER RECOMMENDATIONS", heading_style)
    )

    if career_recommendations:

        for line in str(career_recommendations).splitlines():

            if line.strip():

                story.append(
                    Paragraph(
                        escape(line),
                        body_style
                    )
                )

            else:

                story.append(Spacer(1, 4))

    else:

        story.append(
            Paragraph(
                "No AI career recommendations have been added.",
                body_style
            )
        )

    # --------------------------------------------------
    # DISCLAIMER
    # --------------------------------------------------

    story.append(Spacer(1, 12))

    story.append(
        HRFlowable(
            width="100%",
            thickness=1,
            color=LIGHT_BLUE,
            spaceAfter=10
        )
    )

    story.append(
        Paragraph("IMPORTANT DISCLAIMER", heading_style)
    )

    story.append(
        Paragraph(
            "This assessment is generated using the information "
            "available in CareerCompass AI. Resume skill extraction "
            "and job matching use a keyword-based baseline. "
            "The career readiness score is a project-defined indicator "
            "and is not a validated measure of employability. "
            "Career recommendations are AI-generated suggestions. "
            "This report does not guarantee employment or salary "
            "outcomes. Independently verify important decisions.",
            body_style
        )
    )

    # --------------------------------------------------
    # FOOTER AND PAGE NUMBER
    # --------------------------------------------------

    def add_footer(canvas, doc):

        canvas.saveState()

        page_width, page_height = A4

        canvas.setStrokeColor(LIGHT_BLUE)

        canvas.line(
            20 * mm,
            18 * mm,
            page_width - 20 * mm,
            18 * mm
        )

        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(GREY)

        canvas.drawString(
            20 * mm,
            12 * mm,
            "CareerCompass AI | Career Readiness Report"
        )

        canvas.drawRightString(
            page_width - 20 * mm,
            12 * mm,
            f"Page {doc.page}"
        )

        canvas.restoreState()

    document.build(
        story,
        onFirstPage=add_footer,
        onLaterPages=add_footer
    )

    pdf_content = buffer.getvalue()

    buffer.close()

    return pdf_content
