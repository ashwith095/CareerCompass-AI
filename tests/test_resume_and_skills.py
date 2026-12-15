from io import BytesIO

from reportlab.pdfgen import canvas

import pytest

from src.resume_parser import extract_text_from_pdf
from src.skill_extractor import extract_skills


def create_test_pdf(text):
    buffer = BytesIO()

    pdf = canvas.Canvas(buffer)
    pdf.drawString(50, 750, text)
    pdf.save()

    buffer.seek(0)

    return buffer


# Resume Parser Tests

def test_extract_text_from_valid_pdf():
    pdf = create_test_pdf("Python SQL Data Analytics")

    result = extract_text_from_pdf(pdf)

    assert "Python" in result
    assert "SQL" in result
    assert "Data Analytics" in result


def test_extract_text_from_empty_pdf():
    pdf = create_test_pdf("")

    with pytest.raises(ValueError, match="No readable text found"):
        extract_text_from_pdf(pdf)


def test_invalid_pdf_file():
    pdf = BytesIO(b"This is not a valid PDF")

    with pytest.raises(ValueError, match="Unable to read this PDF"):
        extract_text_from_pdf(pdf)


def test_pdf_reader_resets_file_position():
    pdf = create_test_pdf("CareerCompass AI")

    pdf.seek(5)

    result = extract_text_from_pdf(pdf)

    assert "CareerCompass AI" in result


def test_extract_text_from_multiple_pages():
    buffer = BytesIO()

    pdf = canvas.Canvas(buffer)

    pdf.drawString(50, 750, "Python Developer")
    pdf.showPage()

    pdf.drawString(50, 750, "SQL Data Analyst")
    pdf.save()

    buffer.seek(0)

    result = extract_text_from_pdf(buffer)

    assert "Python Developer" in result
    assert "SQL Data Analyst" in result


# Skill Extractor Tests

def test_extract_multiple_skills():
    text = """
    Python SQL Excel Power BI
    Machine Learning Pandas
    """

    result = extract_skills(text)

    assert "Python" in result
    assert "SQL" in result
    assert "Excel" in result
    assert "Power BI" in result
    assert "Machine Learning" in result
    assert "Pandas" in result


def test_extract_skills_case_insensitive():
    text = "PYTHON sql ExCeL"

    result = extract_skills(text)

    assert "Python" in result
    assert "SQL" in result
    assert "Excel" in result


def test_extract_skills_from_empty_text():
    assert extract_skills("") == []
    assert extract_skills(None) == []


def test_extract_skills_with_no_matches():
    result = extract_skills(
        "I enjoy playing cricket and watching movies."
    )

    assert result == []


def test_skill_extractor_avoids_partial_matches():
    result = extract_skills(
        "I have experience with Python programming."
    )

    assert "Python" in result
    assert "Java" not in result