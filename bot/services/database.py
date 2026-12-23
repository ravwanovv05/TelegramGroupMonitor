import sqlite3
from config import dbPath


def initialize_database():
    with sqlite3.connect(dbPath) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                group_id INTEGER NOT NULL,
                message_id INTEGER NOT NULL,
                sender_id INTEGER,
                sender_name TEXT,
                username TEXT,
                message_text TEXT,
                message_type TEXT,
                message_time TEXT NOT NULL,
                UNIQUE(group_id, message_id)   
            )
        """)

        connection.execute("""
            CREATE INDEX IF NOT EXISTS idx_message_time
            ON messages (message_time)
        """)

