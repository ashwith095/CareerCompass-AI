
import sqlite3
from pathlib import Path


# DATABASE LOCATION

PROJECT_FOLDER = Path(__file__).resolve().parent.parent

DATABASE_FOLDER = PROJECT_FOLDER / "data"

DATABASE_PATH = DATABASE_FOLDER / "careercompass.db"


# CREATE DATABASE AND TABLE

def init_db():

    DATABASE_FOLDER.mkdir(
        parents=True,
        exist_ok=True
    )

    with sqlite3.connect(DATABASE_PATH) as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS topic_progress (
                topic_key TEXT PRIMARY KEY,
                completed INTEGER NOT NULL DEFAULT 0,
                updated_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.commit()


# SAVE TOPIC PROGRESS

def save_topic_progress(topic_key, completed):

    init_db()

    with sqlite3.connect(DATABASE_PATH) as connection:

        connection.execute("""
            INSERT INTO topic_progress (
                topic_key,
                completed,
                updated_at
            )
            VALUES (?, ?, CURRENT_TIMESTAMP)

            ON CONFLICT(topic_key)
            DO UPDATE SET
                completed = excluded.completed,
                updated_at = CURRENT_TIMESTAMP
        """, (
            topic_key,
            int(completed)
        ))

        connection.commit()


# LOAD SAVED TOPIC PROGRESS

def load_topic_progress():

    init_db()

    with sqlite3.connect(DATABASE_PATH) as connection:

        rows = connection.execute("""
            SELECT topic_key, completed
            FROM topic_progress
        """).fetchall()

    return {
        topic_key: bool(completed)
        for topic_key, completed in rows
    }


# GET COMPLETED TOPICS

def load_completed_topics():

    progress = load_topic_progress()

    return {
        topic_key
        for topic_key, completed in progress.items()
        if completed
    }
