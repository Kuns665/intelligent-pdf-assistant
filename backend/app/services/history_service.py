
import sqlite3
import json
from pathlib import Path
from datetime import datetime


DB_PATH = Path("data/history.db")
DB_PATH.parent.mkdir(parents=True, exist_ok=True)


class HistoryService:

    def __init__(self):
        self.create_table()

    def get_connection(self):
        return sqlite3.connect(DB_PATH)

    def create_table(self):
        with self.get_connection() as connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS conversation_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    question TEXT NOT NULL,
                    answer TEXT NOT NULL,
                    sources TEXT,
                    created_at TEXT NOT NULL
                )
            """)

    def save_conversation(self, question, answer, sources=None):

        with self.get_connection() as connection:
            cursor = connection.execute("""
                INSERT INTO conversation_history
                (question, answer, sources, created_at)
                VALUES (?, ?, ?, ?)
            """, (
                question,
                answer,
                json.dumps(sources or [], ensure_ascii=False),
                datetime.now().isoformat()
            ))

            return cursor.lastrowid

    def get_history(self):

        with self.get_connection() as connection:
            connection.row_factory = sqlite3.Row

            rows = connection.execute("""
                SELECT * FROM conversation_history
                ORDER BY id DESC
            """).fetchall()

            history = []

            for row in rows:
                history.append({
                    "id": row["id"],
                    "question": row["question"],
                    "answer": row["answer"],
                    "sources": json.loads(row["sources"] or "[]"),
                    "created_at": row["created_at"]
                })

            return history

    def delete_conversation(self, conversation_id):

        with self.get_connection() as connection:
            cursor = connection.execute("""
                DELETE FROM conversation_history
                WHERE id = ?
            """, (conversation_id,))

            return cursor.rowcount > 0

    def clear_history(self):

        with self.get_connection() as connection:
            connection.execute("""
                DELETE FROM conversation_history
            """)
