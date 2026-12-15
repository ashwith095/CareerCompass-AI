from io import BytesIO

from pypdf import PdfReader

from src.pdf_report_generator import generate_career_pdf
from src.assessment_report_generator import generate_assessment_pdf


def test_career_pdf_generation():

    result = generate_career_pdf(
        recommendation_id=1,
        interests="Data Science and Artificial Intelligence",
        recommendations="Data Analyst\nData Scientist\nML Engineer",
        created_at="2026-12-15"
    )

    assert isinstance(result, bytes)
    assert result.startswith(b"%PDF")


def test_career_pdf_contains_report_content():

    result = generate_career_pdf(
        recommendation_id=101,
        interests="Data Analytics",
        recommendations="Recommended Career: Data Analyst",
        created_at="2026-12-15"
    )

    reader = PdfReader(BytesIO(result))
    text = "\n".join(
        page.extract_text() or ""
        for page in reader.pages
    )

    assert "CAREERCOMPASS AI" in text
    assert "Data Analytics" in text
    assert "Data Analyst" in text


def test_assessment_pdf_generation():

    result = generate_assessment_pdf(
        resume_skills=["Python", "SQL", "Excel"],
        match_results={
            "match_score": 75,
            "matched_skills": ["Python", "SQL"],
            "missing_skills": ["Power BI"]
        },
        roadmap=[
            {
                "skill": "Data Analytics",
                "level": "Beginner",
                "topics": ["Python Basics", "SQL Basics"]
            }
        ],
        completed_topics=2,
        total_topics=5,
        percentage=40,
        career_recommendations="Recommended Career: Data Analyst",
        career_readiness_score=65,
        readiness_components={
            "resume_score": 70,
            "job_score": 75,
            "learning_score": 40,
            "development_score": 60
        }
    )

    assert isinstance(result, bytes)
    assert result.startswith(b"%PDF")


def test_assessment_pdf_contains_report_content():

    result = generate_assessment_pdf(
        resume_skills=["Python", "SQL"],
        match_results={
            "match_score": 80,
            "matched_skills": ["Python"],
            "missing_skills": ["SQL"]
        },
        roadmap=[],
        completed_topics=0,
        total_topics=0,
        percentage=0,
        career_recommendations="Data Analyst",
        career_readiness_score=50
    )

    reader = PdfReader(BytesIO(result))
    text = "\n".join(
        page.extract_text() or ""
        for page in reader.pages
    )

    assert "CAREERCOMPASS AI" in text
    assert "RESUME SKILLS ANALYSIS" in text
    assert "JOB MATCH ANALYSIS" in text
    assert "CAREER READINESS SCORE" in text


def test_assessment_pdf_with_empty_inputs():

    result = generate_assessment_pdf(
        resume_skills=[],
        match_results=None,
        roadmap=[],
        completed_topics=0,
        total_topics=0,
        percentage=0
    )

    assert isinstance(result, bytes)
    assert result.startswith(b"%PDF")