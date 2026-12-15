import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import sqlite3

from src import database
from src import progress_store


def test_database_initialization(tmp_path, monkeypatch):
    test_db = tmp_path / "test_database.db"

    monkeypatch.setattr(database, "DATABASE_PATH", test_db)

    database.initialize_database()

    with sqlite3.connect(test_db) as connection:
        tables = connection.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        ).fetchall()

    table_names = [table[0] for table in tables]

    assert "skill_progress" in table_names
    assert "career_recommendations" in table_names


def test_save_and_load_skill_progress(tmp_path, monkeypatch):
    test_db = tmp_path / "test_database.db"

    monkeypatch.setattr(database, "DATABASE_PATH", test_db)

    database.initialize_database()

    database.save_progress("Python", "Variables", True)
    database.save_progress("Python", "Loops", False)

    result = database.load_progress()

    assert result[("Python", "Variables")] is True
    assert result[("Python", "Loops")] is False


def test_update_existing_skill_progress(tmp_path, monkeypatch):
    test_db = tmp_path / "test_database.db"

    monkeypatch.setattr(database, "DATABASE_PATH", test_db)

    database.initialize_database()

    database.save_progress("Python", "Functions", False)
    database.save_progress("Python", "Functions", True)

    result = database.load_progress()

    assert result[("Python", "Functions")] is True
    assert len(result) == 1


def test_save_and_load_career_recommendations(tmp_path, monkeypatch):
    test_db = tmp_path / "test_database.db"

    monkeypatch.setattr(database, "DATABASE_PATH", test_db)

    database.initialize_database()

    database.save_career_recommendation(
        "Data Science",
        "Data Analyst, Data Scientist"
    )

    result = database.load_career_recommendations()

    assert len(result) == 1
    assert result[0][1] == "Data Science"
    assert "Data Analyst" in result[0][2]


def test_progress_store_initialization(tmp_path, monkeypatch):
    test_db = tmp_path / "progress_store.db"

    monkeypatch.setattr(progress_store, "DATABASE_PATH", test_db)
    monkeypatch.setattr(progress_store, "DATABASE_FOLDER", tmp_path)

    progress_store.init_db()

    assert test_db.exists()


def test_save_and_load_topic_progress(tmp_path, monkeypatch):
    test_db = tmp_path / "progress_store.db"

    monkeypatch.setattr(progress_store, "DATABASE_PATH", test_db)
    monkeypatch.setattr(progress_store, "DATABASE_FOLDER", tmp_path)

    progress_store.save_topic_progress("Python Basics", True)
    progress_store.save_topic_progress("SQL Basics", False)

    result = progress_store.load_topic_progress()

    assert result["Python Basics"] is True
    assert result["SQL Basics"] is False


def test_update_topic_progress(tmp_path, monkeypatch):
    test_db = tmp_path / "progress_store.db"

    monkeypatch.setattr(progress_store, "DATABASE_PATH", test_db)
    monkeypatch.setattr(progress_store, "DATABASE_FOLDER", tmp_path)

    progress_store.save_topic_progress("Python Functions", False)
    progress_store.save_topic_progress("Python Functions", True)

    result = progress_store.load_topic_progress()

    assert result["Python Functions"] is True
    assert len(result) == 1


def test_load_completed_topics(tmp_path, monkeypatch):
    test_db = tmp_path / "progress_store.db"

    monkeypatch.setattr(progress_store, "DATABASE_PATH", test_db)
    monkeypatch.setattr(progress_store, "DATABASE_FOLDER", tmp_path)

    progress_store.save_topic_progress("Python", True)
    progress_store.save_topic_progress("SQL", False)
    progress_store.save_topic_progress("Pandas", True)

    result = progress_store.load_completed_topics()

    assert "Python" in result
    assert "Pandas" in result
    assert "SQL" not in result