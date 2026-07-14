import sqlite3

from app.storage import init_db, list_posts, save_post


def test_save_post_creates_database_and_saves_data(tmp_path, monkeypatch):
    monkeypatch.setattr("app.storage.DB_PATH", tmp_path / "posts.db")

    init_db()
    save_post({"id": 1, "title": "Test title", "body": "Test body"})

    with sqlite3.connect(tmp_path / "posts.db") as conn:
        row = conn.execute("SELECT id, title, body FROM posts WHERE id = 1").fetchone()

    assert row == (1, "Test title", "Test body")


def test_list_posts_returns_stored_rows(tmp_path, monkeypatch):
    monkeypatch.setattr("app.storage.DB_PATH", tmp_path / "posts.db")

    init_db()
    save_post({"id": 2, "title": "Another title", "body": "Another body"})

    posts = list_posts()

    assert posts == [{"id": 2, "title": "Another title", "body": "Another body"}]
