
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
