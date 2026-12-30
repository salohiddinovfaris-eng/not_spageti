import sqlite3 
from pathlib import Path

def init_db():
    path = Path(__file__).with_name('bot.db')

    db = sqlite3.connect(path)

    db.execute("""CREATE TABLE IF NOT EXISTS events (
    kind TEXT NOT NULL,
    user_id INTEGER NOT NULL 
    )""")

    db.commit()
    return db


def record(db, kind, user_id):
    with db:
        db.execute(
            """INSERT INTO events (kind, user_id)
            VALUES (?, ?)""", (kind, user_id)
        )

def get_status(db):
    return db.execute(
        """SELECT 
        COUNT(CASE WHEN kind = 'message' THEN 1 END),
        COUNT(CASE WHEN kind = 'button' THEN 1 END),
        COUNT(CASE WHEN kind = 'violation' THEN 1 END),
        COUNT(CASE WHEN kind = 'join' THEN 1 END),
        COUNT(DISTINCT CASE WHEN kind = 'violation' THEN  user_id END)
        FROM events 
        """).fetchone()