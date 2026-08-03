import sqlite3
from typing import Generator

DATABASE_URL = "tasks.db"

def get_db() -> Generator[sqlite3.Connection, None, None]:
    conn = sqlite3.connect(DATABASE_URL, check_same_thread=False)
    
    conn.row_factory = sqlite3.Row
    
    conn.execute("PRAGMA journal_mode=WAL;")
    
    try:
        yield conn
    finally:
        conn.close()

def init_db() -> None:
    with sqlite3.connect(DATABASE_URL) as conn:
        cursor = conn.cursor()
        cursor.execute("""
                CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                status TEXT NOT NULL DEFAULT 'Pending',
                priority INTEGER NOT NULL DEFAULT 1,
                due_date TEXT
            )
        """)