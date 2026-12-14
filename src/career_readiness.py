
def calculate_career_readiness(
    resume_skills,
    match_results,
    completed_topics,
    total_topics
):
    """
    Calculate a project-defined career readiness score.
    Returns the total score and individual component scores.
    """

    # 1. Resume skills score
    skill_count = len(resume_skills or [])

    resume_score = min(
        round((skill_count / 10) * 100),
        100
    )

    # 2. Job match score
    if match_results:
        job_score = max(
            0,
            min(
                float(match_results.get("match_score", 0)),
                100
            )
        )
    else:
        job_score = 0

    # 3. Learning progress score
    if total_topics > 0:
        learning_score = (
            completed_topics / total_topics
        ) * 100
    else:
        learning_score = 0

    # 4. Skill development score
    if match_results:
        matched = len(
            match_results.get("matched_skills", [])
        )

        missing = len(
            match_results.get("missing_skills", [])
        )

        total_job_skills = matched + missing

        development_score = (
            (matched / total_job_skills) * 100
            if total_job_skills else 0
        )
    else:
        development_score = 0

    # Weighted total
    total_score = (
        resume_score * 0.20
        + job_score * 0.40
        + learning_score * 0.25
        + development_score * 0.15
    )

    total_score = round(total_score)

    components = {
        "resume_score": round(resume_score),
        "job_score": round(job_score),
        "learning_score": round(learning_score),
        "development_score": round(development_score)
    }

    return total_score, components
