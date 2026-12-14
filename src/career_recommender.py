
from src.ai_assistant import generate_career_guidance


def recommend_career_paths(
    resume_skills,
    interests,
    match_results=None
):
    if not interests or not interests.strip():
        return "Please enter your career interests."

    skills = resume_skills or []

    if skills:
        skills_text = ", ".join(skills)
    else:
        skills_text = "No resume skills available yet."

    match_context = "Job matching has not been completed."

    if match_results:
        match_context = f"""
        Job Match Score: {match_results.get("match_score", 0)}%

        Matched Skills:
        {", ".join(match_results.get("matched_skills", []))}

        Missing Skills:
        {", ".join(match_results.get("missing_skills", []))}
        """

    prompt = f"""
    You are CareerCompass AI, a career recommendation expert.

    STUDENT RESUME SKILLS:
    {skills_text}

    STUDENT CAREER INTERESTS:
    {interests}

    JOB MATCH INFORMATION:
    {match_context}

    Recommend the top 3 suitable career paths for this student.

    For each career path, explain:

    1. Career name
    2. Why it suits the student
    3. Suitable entry-level job roles
    4. Skills the student already has
    5. Skills the student should develop
    6. A practical 30-day starting plan

    Important rules:
    - Consider the student's actual skills and interests.
    - Do not invent qualifications or experience.
    - Be realistic about beginner-level opportunities.
    - Prefer affordable or free learning resources.
    - Do not guarantee employment or salary.
    - Explain recommendations in simple language.

    Format the answer using clear headings and bullet points.
    """

    return generate_career_guidance(prompt)
