
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.career_readiness import calculate_career_readiness

def test_empty_profile():
    score, components = calculate_career_readiness(
        resume_skills=[],
        match_results=None,
        completed_topics=0,
        total_topics=0
    )

    assert score == 0
    assert all(value == 0 for value in components.values())


def test_fully_completed_profile():
    score, components = calculate_career_readiness(
        resume_skills=[f"Skill {i}" for i in range(10)],
        match_results={
            "match_score": 100,
            "matched_skills": ["Python", "SQL", "ML"],
            "missing_skills": []
        },
        completed_topics=10,
        total_topics=10
    )

    assert score == 100
    assert all(value == 100 for value in components.values())


def test_partial_profile():
    score, components = calculate_career_readiness(
        resume_skills=["Python", "SQL", "Excel", "Power BI", "ML"],
        match_results={
            "match_score": 80,
            "matched_skills": ["Python", "SQL", "ML"],
            "missing_skills": ["AWS", "Docker"]
        },
        completed_topics=5,
        total_topics=10
    )

    assert score == 64
    assert components["resume_score"] == 50
    assert components["job_score"] == 80
    assert components["learning_score"] == 50
    assert components["development_score"] == 60


def test_score_limits():
    score, components = calculate_career_readiness(
        resume_skills=[f"Skill {i}" for i in range(15)],
        match_results={
            "match_score": 150,
            "matched_skills": ["Python"],
            "missing_skills": []
        },
        completed_topics=10,
        total_topics=10
    )

    assert score == 100
    assert components["resume_score"] == 100
    assert components["job_score"] == 100
    assert components["learning_score"] == 100
    assert components["development_score"] == 100

if __name__ == "__main__":
    test_empty_profile()
    test_fully_completed_profile()
    test_partial_profile()
    test_score_limits()

    print("Career Readiness Tests: ALL PASSED")
    print("1. Empty profile: PASS")
    print("2. Fully completed profile: PASS")
    print("3. Partial profile: PASS")
    print("4. Score limits: PASS")