
import sqlite3
from pathlib import Path


# PROJECT DATABASE LOCATION

PROJECT_FOLDER = Path(__file__).resolve().parent.parent

DATABASE_FOLDER = PROJECT_FOLDER / "data"

DATABASE_FOLDER.mkdir(exist_ok=True)

DATABASE_PATH = DATABASE_FOLDER / "careercompass.db"


# CONNECT TO DATABASE

def get_connection():

    connection = sqlite3.connect(DATABASE_PATH)

    return connection


# CREATE DATABASE TABLE

def initialize_database():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS skill_progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            skill TEXT NOT NULL,
            topic TEXT NOT NULL,
            completed INTEGER DEFAULT 0,
            UNIQUE(skill, topic)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS career_recommendations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            interests TEXT NOT NULL,
            recommendations TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS conversation_memory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS student_profile (
            id INTEGER PRIMARY KEY CHECK (id = 1),
            education TEXT DEFAULT '',
            career_goal TEXT DEFAULT '',
            experience_level TEXT DEFAULT '',
            technical_skills TEXT DEFAULT '',
            learning_preference TEXT DEFAULT '',
            daily_study_time TEXT DEFAULT '',
            interests TEXT DEFAULT '',
            career_preferences TEXT DEFAULT '',
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()

    connection.close()


# SAVE SKILL PROGRESS

def save_progress(skill, topic, completed):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO skill_progress
        (skill, topic, completed)

        VALUES (?, ?, ?)

        ON CONFLICT(skill, topic)
        DO UPDATE SET completed = excluded.completed
    """, (skill, topic, int(completed)))

    connection.commit()

    connection.close()


# LOAD SKILL PROGRESS

def load_progress():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT skill, topic, completed
        FROM skill_progress
    """)

    records = cursor.fetchall()

    connection.close()

    return {
        (skill, topic): bool(completed)
        for skill, topic, completed in records
    }

def save_career_recommendation(interests, recommendations):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO career_recommendations
        (interests, recommendations)
        VALUES (?, ?)
    """, (interests, recommendations))

    connection.commit()
    connection.close()


def load_career_recommendations():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, interests, recommendations, created_at
        FROM career_recommendations
        ORDER BY id DESC
    """)

    records = cursor.fetchall()
    connection.close()

    return records
# SAVE CHAT MESSAGE

def save_chat_message(role, content):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO conversation_memory (role, content)
        VALUES (?, ?)
    """, (role, content))

    connection.commit()
    connection.close()


# LOAD CHAT HISTORY

def load_chat_history(limit=50):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT role, content
        FROM conversation_memory
        ORDER BY id DESC
        LIMIT ?
    """, (limit,))

    records = cursor.fetchall()

    connection.close()

    return [
        {"role": role, "content": content}
        for role, content in reversed(records)
    ]


# CLEAR CHAT HISTORY

def clear_chat_history():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("DELETE FROM conversation_memory")

    connection.commit()
    connection.close()

    # ------------------------------------------
# STUDENT PROFILE MANAGEMENT
# ------------------------------------------

def save_student_profile(profile):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO student_profile (
            id,
            education,
            career_goal,
            experience_level,
            technical_skills,
            learning_preference,
            daily_study_time,
            interests,
            career_preferences,
            updated_at
        )
        VALUES (1, ?, ?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)

        ON CONFLICT(id)
        DO UPDATE SET
            education = excluded.education,
            career_goal = excluded.career_goal,
            experience_level = excluded.experience_level,
            technical_skills = excluded.technical_skills,
            learning_preference = excluded.learning_preference,
            daily_study_time = excluded.daily_study_time,
            interests = excluded.interests,
            career_preferences = excluded.career_preferences,
            updated_at = CURRENT_TIMESTAMP
    """, (
        profile.get("education", ""),
        profile.get("career_goal", ""),
        profile.get("experience_level", ""),
        profile.get("technical_skills", ""),
        profile.get("learning_preference", ""),
        profile.get("daily_study_time", ""),
        profile.get("interests", ""),
        profile.get("career_preferences", "")
    ))

    connection.commit()
    connection.close()


def load_student_profile():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            education,
            career_goal,
            experience_level,
            technical_skills,
            learning_preference,
            daily_study_time,
            interests,
            career_preferences
        FROM student_profile
        WHERE id = 1
    """)

    record = cursor.fetchone()

    connection.close()

    if not record:
        return {}

    fields = [
        "education",
        "career_goal",
        "experience_level",
        "technical_skills",
        "learning_preference",
        "daily_study_time",
        "interests",
        "career_preferences"
    ]

    return dict(zip(fields, record))