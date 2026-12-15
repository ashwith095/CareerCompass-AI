from src.job_matcher import analyze_skill_match


def test_perfect_skill_match():
    result = analyze_skill_match(
        ["Python", "SQL", "Excel"],
        ["Python", "SQL", "Excel"]
    )

    assert result["match_score"] == 100
    assert len(result["matched_skills"]) == 3
    assert result["missing_skills"] == []


def test_partial_skill_match():
    result = analyze_skill_match(
        ["Python", "SQL"],
        ["Python", "SQL", "Excel", "Power BI"]
    )

    assert result["match_score"] == 50
    assert result["matched_skills"] == ["Python", "SQL"]
    assert result["missing_skills"] == ["Excel", "Power BI"]


def test_zero_skill_match():
    result = analyze_skill_match(
        ["Java", "C++"],
        ["Python", "SQL"]
    )

    assert result["match_score"] == 0
    assert result["matched_skills"] == []
    assert result["missing_skills"] == ["Python", "SQL"]


def test_empty_resume_skills():
    result = analyze_skill_match(
        [],
        ["Python", "SQL"]
    )

    assert result["match_score"] == 0
    assert result["matched_skills"] == []
    assert len(result["missing_skills"]) == 2


def test_empty_job_skills():
    result = analyze_skill_match(
        ["Python", "SQL"],
        []
    )

    assert result["match_score"] == 0
    assert result["matched_skills"] == []
    assert result["missing_skills"] == []
    assert result["additional_skills"] == ["Python", "SQL"]


def test_additional_resume_skills():
    result = analyze_skill_match(
        ["Python", "SQL", "Excel", "Java"],
        ["Python", "SQL"]
    )

    assert result["additional_skills"] == ["Excel", "Java"]


def test_all_result_keys():
    result = analyze_skill_match(
        ["Python"],
        ["Python", "SQL"]
    )

    assert "match_score" in result
    assert "matched_skills" in result
    assert "missing_skills" in result
    assert "additional_skills" in result


def test_decimal_match_percentage():
    result = analyze_skill_match(
        ["Python"],
        ["Python", "SQL", "Excel"]
    )

    assert result["match_score"] == 33.33