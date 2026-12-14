
from src.career_recommender import recommend_career_paths

# Sample student profile
resume_skills = [
    "Python",
    "SQL",
    "Excel",
    "Data Analysis",
    "Pandas",
    "Communication"
]

# Student interests
interests = "Data Science, Artificial Intelligence and Data Analytics"

# Sample job matching results
match_results = {
    "match_score": 75,
    "matched_skills": ["Python", "SQL", "Excel"],
    "missing_skills": ["Machine Learning"]
}

print("\n===================================")
print(" CAREERCOMPASS AI - CAREER TEST")
print("===================================\n")

print("Generating career recommendations...")

result = recommend_career_paths(
    resume_skills=resume_skills,
    interests=interests,
    match_results=match_results
)

print("\nCAREER RECOMMENDATIONS")
print("======================\n")

print(result)

print("\n===================================")
print(" TEST COMPLETED")
print("===================================")
