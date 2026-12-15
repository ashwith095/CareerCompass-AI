from unittest.mock import patch

from src.career_recommender import recommend_career_paths


def test_empty_interests():
    result = recommend_career_paths(
        resume_skills=["Python", "SQL"],
        interests="",
        match_results=None
    )

    assert result == "Please enter your career interests."


def test_whitespace_interests():
    result = recommend_career_paths(
        resume_skills=["Python"],
        interests="   ",
        match_results=None
    )

    assert result == "Please enter your career interests."


@patch("src.career_recommender.generate_career_guidance")
def test_valid_career_recommendation(mock_guidance):
    mock_guidance.return_value = "Data Analyst and Data Scientist recommendations."

    result = recommend_career_paths(
        resume_skills=["Python", "SQL", "Excel"],
        interests="Data Science",
        match_results=None
    )

    assert result == "Data Analyst and Data Scientist recommendations."
    mock_guidance.assert_called_once()


@patch("src.career_recommender.generate_career_guidance")
def test_recommendation_with_job_match_results(mock_guidance):
    mock_guidance.return_value = "Career recommendations generated."

    match_results = {
        "match_score": 75,
        "matched_skills": ["Python", "SQL"],
        "missing_skills": ["Machine Learning"]
    }

    recommend_career_paths(
        resume_skills=["Python", "SQL"],
        interests="Artificial Intelligence",
        match_results=match_results
    )

    prompt = mock_guidance.call_args[0][0]

    assert "75%" in prompt
    assert "Python" in prompt
    assert "Machine Learning" in prompt


@patch("src.career_recommender.generate_career_guidance")
def test_recommendation_without_resume_skills(mock_guidance):
    mock_guidance.return_value = "Beginner career recommendations."

    result = recommend_career_paths(
        resume_skills=[],
        interests="Data Analytics",
        match_results=None
    )

    prompt = mock_guidance.call_args[0][0]

    assert result == "Beginner career recommendations."
    assert "No resume skills available yet." in prompt


@patch("src.career_recommender.generate_career_guidance")
def test_recommendation_without_job_matching(mock_guidance):
    mock_guidance.return_value = "Career recommendations generated."

    recommend_career_paths(
        resume_skills=["Python"],
        interests="Data Science",
        match_results=None
    )

    prompt = mock_guidance.call_args[0][0]

    assert "Job matching has not been completed." in prompt