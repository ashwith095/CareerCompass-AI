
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
    KeepTogether
)


NAVY = colors.HexColor("#14213D")
BLUE = colors.HexColor("#2563EB")
LIGHT_BLUE = colors.HexColor("#DBEAFE")
GREY = colors.HexColor("#64748B")
LIGHT_GREY = colors.HexColor("#F1F5F9")
WHITE = colors.white


def generate_career_pdf(
    recommendation_id,
    interests,
    recommendations,
    created_at
):
    """
    Generate a professionally formatted career report.
    Returns PDF content as bytes.
    """

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=20 * mm,
        leftMargin=20 * mm,
        topMargin=24 * mm,
        bottomMargin=24 * mm,
        title="CareerCompass AI Career Assessment",
        author="CareerCompass AI"
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ProfessionalTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=27,
        leading=33,
        textColor=BLUE,
        alignment=TA_CENTER,
        spaceAfter=10
    )

    subtitle_style = ParagraphStyle(
        "ProfessionalSubtitle",
        parent=styles["Normal"],
        fontSize=10,
        leading=15,
        textColor=GREY,
        alignment=TA_CENTER,
        spaceAfter=18
    )

    heading_style = ParagraphStyle(
        "ProfessionalHeading",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=14,
        leading=19,
        textColor=BLUE,
        spaceBefore=13,
        spaceAfter=8
    )

    body_style = ParagraphStyle(
        "ProfessionalBody",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=10,
        leading=16,
        textColor=NAVY,
        spaceAfter=7
    )

    metadata_style = ParagraphStyle(
        "Metadata",
        parent=styles["BodyText"],
        fontSize=10,
        leading=17,
        textColor=NAVY,
        spaceAfter=5
    )

    disclaimer_style = ParagraphStyle(
        "ProfessionalDisclaimer",
        parent=styles["BodyText"],
        fontSize=9,
        leading=14,
        textColor=GREY
    )

    story = []

    # --------------------------------------------------
    # REPORT HEADER
    # --------------------------------------------------

    story.append(Spacer(1, 15 * mm))

    story.append(
        Paragraph("CAREERCOMPASS AI", title_style)
    )

    story.append(
        Paragraph(
            "YOUR PERSONALIZED CAREER ASSESSMENT",
            subtitle_style
        )
    )

    story.append(
        HRFlowable(
            width="100%",
            thickness=2,
            color=BLUE,
            spaceBefore=5,
            spaceAfter=18
        )
    )

    story.append(
        Paragraph(
            "Navigate Your Career With Confidence",
            ParagraphStyle(
                "Tagline",
                parent=body_style,
                fontSize=12,
                alignment=TA_CENTER,
                textColor=NAVY,
                spaceAfter=20
            )
        )
    )

    # --------------------------------------------------
    # REPORT DETAILS
    # --------------------------------------------------

    story.append(
        Paragraph("01 | REPORT DETAILS", heading_style)
    )

    metadata = [
        f"<b>Report ID:</b> {escape(str(recommendation_id))}",
        f"<b>Date Created:</b> {escape(str(created_at))}"
    ]

    for item in metadata:
        story.append(
            Paragraph(item, metadata_style)
        )

    story.append(Spacer(1, 7))

    # --------------------------------------------------
    # CAREER INTERESTS
    # --------------------------------------------------

    story.append(
        Paragraph("02 | YOUR CAREER INTERESTS", heading_style)
    )

    story.append(
        Paragraph(
            escape(str(interests)).replace("\n", "<br/>"),
            body_style
        )
    )

    # --------------------------------------------------
    # AI CAREER RECOMMENDATIONS
    # --------------------------------------------------

    story.append(
        Paragraph(
            "03 | PERSONALIZED CAREER RECOMMENDATIONS",
            heading_style
        )
    )

    recommendation_lines = str(recommendations).splitlines()

    for line in recommendation_lines:

        safe_line = escape(line)

        if not safe_line.strip():

            story.append(Spacer(1, 4))

        elif safe_line.startswith("#"):

            heading_text = safe_line.lstrip("#").strip()

            story.append(
                Paragraph(
                    heading_text,
                    ParagraphStyle(
                        "RecommendationSubheading",
                        parent=body_style,
                        fontName="Helvetica-Bold",
                        fontSize=11,
                        textColor=BLUE,
                        spaceBefore=8,
                        spaceAfter=5
                    )
                )
            )

        else:

            story.append(
                Paragraph(
                    safe_line.replace("\t", "&nbsp;&nbsp;&nbsp;&nbsp;"),
                    body_style
                )
            )

    # --------------------------------------------------
    # DISCLAIMER
    # --------------------------------------------------

    disclaimer_section = [
        HRFlowable(
            width="100%",
            thickness=1,
            color=LIGHT_BLUE,
            spaceBefore=15,
            spaceAfter=10
        ),
        Paragraph(
            "04 | IMPORTANT DISCLAIMER",
            heading_style
        ),
        Paragraph(
            "This report contains AI-generated career guidance "
            "and informational suggestions. It does not guarantee "
            "employment, salary, admission or career outcomes. "
            "Please independently verify important career decisions.",
            disclaimer_style
        )
    ]

    story.append(
        KeepTogether(disclaimer_section)
    )

    # --------------------------------------------------
    # PAGE HEADER AND FOOTER
    # --------------------------------------------------

    def draw_page(canvas, doc):

        canvas.saveState()

        page_width, page_height = A4

        # Header line

        canvas.setStrokeColor(LIGHT_BLUE)
        canvas.setLineWidth(1)

        canvas.line(
            20 * mm,
            page_height - 15 * mm,
            page_width - 20 * mm,
            page_height - 15 * mm
        )

        # Footer line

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
            "CareerCompass AI | Career Assessment"
        )

        canvas.drawRightString(
            page_width - 20 * mm,
            12 * mm,
            f"Page {doc.page}"
        )

        canvas.restoreState()

    # --------------------------------------------------
    # BUILD PDF
    # --------------------------------------------------

    document.build(
        story,
        onFirstPage=draw_page,
        onLaterPages=draw_page
    )

    pdf_bytes = buffer.getvalue()

    buffer.close()

    return pdf_bytes
