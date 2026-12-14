
ROADMAP_DATABASE = {
    "Python": {
        "level": "Beginner",
        "topics": [
            "Python basics",
            "Variables and data types",
            "Loops and functions",
            "Lists and dictionaries"
        ]
    },

    "SQL": {
        "level": "Beginner",
        "topics": [
            "SQL fundamentals",
            "SELECT and WHERE",
            "GROUP BY and ORDER BY",
            "Joins and subqueries"
        ]
    },

    "Excel": {
        "level": "Beginner",
        "topics": [
            "Excel formulas",
            "Sorting and filtering",
            "Pivot tables",
            "Data cleaning"
        ]
    },

    "Power BI": {
        "level": "Intermediate",
        "topics": [
            "Power BI interface",
            "Data transformation",
            "Data modelling",
            "Interactive dashboards"
        ]
    },

    "Pandas": {
        "level": "Intermediate",
        "topics": [
            "Series and DataFrames",
            "Reading CSV files",
            "Data cleaning",
            "Data analysis"
        ]
    },

    "Statistics": {
        "level": "Beginner",
        "topics": [
            "Mean, median and mode",
            "Probability",
            "Standard deviation",
            "Hypothesis testing"
        ]
    },

    "Machine Learning": {
        "level": "Intermediate",
        "topics": [
            "Supervised learning",
            "Unsupervised learning",
            "Regression",
            "Classification",
            "Model evaluation"
        ]
    },

    "Data Visualization": {
        "level": "Beginner",
        "topics": [
            "Chart fundamentals",
            "Matplotlib",
            "Seaborn",
            "Data storytelling"
        ]
    }
}


def generate_roadmap(missing_skills):

    roadmap = []

    for skill in missing_skills:

        if skill in ROADMAP_DATABASE:

            roadmap.append({
                "skill": skill,
                "level": ROADMAP_DATABASE[skill]["level"],
                "topics": ROADMAP_DATABASE[skill]["topics"]
            })

        else:

            roadmap.append({
                "skill": skill,
                "level": "Explore",
                "topics": [
                    f"Learn {skill} fundamentals",
                    f"Practise {skill}",
                    f"Build a project using {skill}"
                ]
            })

    return roadmap
