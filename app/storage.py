import sqlite3
from pathlib import Path


DB_PATH = Path(__file__).resolve().parent.parent / "data" / "posts.db"


def init_db() -> None:
    """Create the database and table if they do not exist."""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS posts (
                id INTEGER PRIMARY KEY,
                title TEXT NOT NULL,
                body TEXT NOT NULL
            )
            """
        )
        conn.commit()


def save_post(post: dict) -> None:
    """Persist a single post in SQLite."""
    init_db()

    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT OR REPLACE INTO posts (id, title, body) VALUES (?, ?, ?)",
            (post["id"], post["title"], post["body"]),
        )
        conn.commit()


def list_posts() -> list[dict]:
    """Return all stored posts ordered by id."""
    init_db()

    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, title, body FROM posts ORDER BY id")
        rows = cursor.fetchall()

    return [{"id": row[0], "title": row[1], "body": row[2]} for row in rows]
