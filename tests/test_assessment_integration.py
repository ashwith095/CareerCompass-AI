import sys
from pathlib import Path
from io import BytesIO

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pypdf import PdfReader

from src.career_readiness import calculate_career_readiness
from src.assessment_report_generator import generate_assessment_pdf


def test_career_readiness_pdf_integration():

    # Step 1: Prepare sample career profile
    resume_skills = [
        "Python",
        "SQL",
        "Excel",
        "Power BI",
        "Machine Learning"
    ]

    match_results = {
        "match_score": 80,
        "matched_skills": ["Python", "SQL", "ML"],
        "missing_skills": ["AWS", "Docker"]
    }

    completed_topics = 5
    total_topics = 10

    roadmap = [
        {
            "skill": "Python",
            "level": "Beginner",
            "topics": ["Python basics", "Variables"]
        }
    ]

    # Step 2: Calculate career readiness
    score, components = calculate_career_readiness(
        resume_skills,
        match_results,
        completed_topics,
        total_topics
    )

    assert score == 64

    # Step 3: Generate consolidated assessment PDF
    pdf_content = generate_assessment_pdf(
        resume_skills=resume_skills,
        match_results=match_results,
        roadmap=roadmap,
        completed_topics=completed_topics,
        total_topics=total_topics,
        percentage=50,
        career_recommendations="Improve Python and SQL skills.",
        career_readiness_score=score,
        readiness_components=components
    )

    # Step 4: Verify PDF generation
    assert pdf_content.startswith(b"%PDF")

    # Step 5: Extract generated PDF text
    reader = PdfReader(BytesIO(pdf_content))

    extracted_text = "\n".join(
        page.extract_text() or ""
        for page in reader.pages
    )

    # Step 6: Verify readiness score and components
    assert "64 / 100" in extracted_text
    assert "Resume Skills" in extracted_text
    assert "Job Match" in extracted_text
    assert "Learning Progress" in extracted_text
    assert "Skill Development" in extracted_text

    assert "50%" in extracted_text
    assert "80%" in extracted_text
    assert "60%" in extracted_text

    print("Career Readiness PDF Integration: PASSED")