
import re


SKILL_DATABASE = {
    "Python": ["python"],
    "Java": ["java"],
    "SQL": ["sql"],
    "Excel": ["excel", "microsoft excel"],
    "Power BI": ["power bi"],
    "Tableau": ["tableau"],
    "Machine Learning": [
        "machine learning",
        "ml"
    ],
    "Deep Learning": ["deep learning"],
    "Data Analysis": [
        "data analysis",
        "data analytics"
    ],
    "Data Visualization": [
        "data visualization",
        "data visualisation"
    ],
    "Statistics": ["statistics", "statistical analysis"],
    "NumPy": ["numpy"],
    "Pandas": ["pandas"],
    "Scikit-learn": [
        "scikit-learn",
        "sklearn"
    ],
    "TensorFlow": ["tensorflow"],
    "PyTorch": ["pytorch"],
    "Natural Language Processing": [
        "natural language processing",
        "nlp"
    ],
    "Generative AI": [
        "generative ai",
        "gen ai"
    ],
    "Git": ["git"],
    "GitHub": ["github"],
    "Communication": ["communication"],
    "Problem Solving": ["problem solving"],
}


def extract_skills(text):
    """
    Identify known skills in a given text.
    """

    if not text:
        return []

    text = text.lower()

    found_skills = []

    for skill, keywords in SKILL_DATABASE.items():

        for keyword in keywords:

            pattern = (
                r"(?<!\w)"
                + re.escape(keyword.lower())
                + r"(?!\w)"
            )

            if re.search(pattern, text):
                found_skills.append(skill)
                break

    return found_skills
