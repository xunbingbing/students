import sqlite3
from pathlib import Path

DB_FILE = Path(__file__).with_name("students.db")

CREATE_SQL = """
CREATE TABLE IF NOT EXISTS students (
    id    INTEGER PRIMARY KEY AUTOINCREMENT,
    name  TEXT    NOT NULL,
    score INTEGER NOT NULL
)
"""

def load_all():
    """读出全部记录，返回 dict 列表。"""
    conn = sqlite3.connect(DB_FILE)
    try:
        conn.execute(CREATE_SQL)
        rows = conn.execute("SELECT name, score FROM students ORDER BY id").fetchall()
        return [{"name": name, "score": score} for name, score in rows]
    finally:
        conn.close()

def save_all(records):
    """全量覆盖写入。"""
    conn = sqlite3.connect(DB_FILE)
    try:
        conn.execute(CREATE_SQL)
        conn.execute("DELETE FROM students")
        conn.executemany(
            "INSERT INTO students (name, score) VALUES (?, ?)",
            [(r["name"], r["score"]) for r in records],
        )
        conn.commit()
    finally:
        conn.close()