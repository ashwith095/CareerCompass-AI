
def analyze_skill_match(resume_skills, job_skills):
    """
    Compare resume skills with job requirements.
    """

    resume_set = set(resume_skills)
    job_set = set(job_skills)

    matched_skills = [
        skill for skill in job_skills
        if skill in resume_set
    ]

    missing_skills = [
        skill for skill in job_skills
        if skill not in resume_set
    ]

    additional_skills = [
        skill for skill in resume_skills
        if skill not in job_set
    ]

    if job_skills:
        match_score = round(
            len(matched_skills) / len(job_skills) * 100,
            2
        )
    else:
        match_score = 0

    return {
        "match_score": match_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "additional_skills": additional_skills
    }
