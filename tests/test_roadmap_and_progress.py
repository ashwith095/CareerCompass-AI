import pytest

from src.roadmap_generator import generate_roadmap
from src.progress_dashboard import calculate_progress_summary


# ROADMAP GENERATOR TESTS

def test_generate_python_roadmap():

    result = generate_roadmap(["Python"])

    assert len(result) == 1
    assert result[0]["skill"] == "Python"
    assert result[0]["level"] == "Beginner"
    assert len(result[0]["topics"]) == 4


def test_generate_multiple_skill_roadmaps():

    result = generate_roadmap(["Python", "SQL", "Excel"])

    assert len(result) == 3

    skills = [item["skill"] for item in result]

    assert skills == ["Python", "SQL", "Excel"]


def test_unknown_skill_roadmap():

    result = generate_roadmap(["Cloud Computing"])

    assert result[0]["skill"] == "Cloud Computing"
    assert result[0]["level"] == "Explore"
    assert len(result[0]["topics"]) == 3


def test_empty_skill_list():

    result = generate_roadmap([])

    assert result == []


def test_roadmap_contains_required_keys():

    result = generate_roadmap(["Machine Learning"])

    assert set(result[0].keys()) == {
        "skill",
        "level",
        "topics"
    }


def test_roadmap_topics_are_not_empty():

    result = generate_roadmap(["Power BI"])

    assert len(result[0]["topics"]) > 0


# PROGRESS DASHBOARD TESTS

def test_empty_roadmap_progress():

    result = calculate_progress_summary([], {})

    assert result["total_topics"] == 0
    assert result["completed_topics"] == 0
    assert result["remaining_topics"] == 0
    assert result["overall_percentage"] == 0


def test_zero_completed_topics():

    roadmap = generate_roadmap(["Python"])

    result = calculate_progress_summary(roadmap, {})

    assert result["total_topics"] == 4
    assert result["completed_topics"] == 0
    assert result["remaining_topics"] == 4
    assert result["overall_percentage"] == 0


def test_fully_completed_roadmap():

    roadmap = generate_roadmap(["Python"])

    saved_progress = {
        f"Python_{index}_{topic}": True
        for index, topic in enumerate(roadmap[0]["topics"])
    }

    result = calculate_progress_summary(
        roadmap,
        saved_progress
    )

    assert result["completed_topics"] == 4
    assert result["remaining_topics"] == 0
    assert result["overall_percentage"] == 100


def test_partial_learning_progress():

    roadmap = generate_roadmap(["Python"])

    saved_progress = {
        "Python_0_Python basics": True,
        "Python_1_Variables and data types": True
    }

    result = calculate_progress_summary(
        roadmap,
        saved_progress
    )

    assert result["completed_topics"] == 2
    assert result["remaining_topics"] == 2
    assert result["overall_percentage"] == 50


def test_multiple_skill_progress():

    roadmap = generate_roadmap(["Python", "SQL"])

    saved_progress = {
        "Python_0_Python basics": True,
        "SQL_0_SQL fundamentals": True
    }

    result = calculate_progress_summary(
        roadmap,
        saved_progress
    )

    assert result["total_topics"] == 8
    assert result["completed_topics"] == 2
    assert result["remaining_topics"] == 6
    assert result["overall_percentage"] == 25


def test_skill_wise_progress_details():

    roadmap = generate_roadmap(["Python"])

    saved_progress = {
        "Python_0_Python basics": True
    }

    result = calculate_progress_summary(
        roadmap,
        saved_progress
    )

    skill = result["skill_details"][0]

    assert skill["skill"] == "Python"
    assert skill["total"] == 4
    assert skill["completed"] == 1
    assert skill["remaining"] == 3
    assert skill["percentage"] == 25.0


def test_progress_percentage_limits():

    roadmap = generate_roadmap(["Python"])

    result = calculate_progress_summary(roadmap, {})

    assert 0 <= result["overall_percentage"] <= 100