"""Conversation history management using SQLite."""

import aiosqlite
from typing import List, Dict, Optional
from datetime import datetime

from .config import config


class HistoryManager:
    """Manages conversation history in SQLite database."""

    def __init__(self, db_path: Optional[str] = None):
        self.db_path = db_path or config.DB_PATH

    async def init_db(self):
        """Initialize the database schema."""
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute("""
                CREATE TABLE IF NOT EXISTS messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    chat_id INTEGER NOT NULL,
                    user_id INTEGER NOT NULL,
                    message_id INTEGER NOT NULL,
                    role TEXT NOT NULL,
                    content TEXT NOT NULL,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)

            await db.execute("""
                CREATE TABLE IF NOT EXISTS chat_contexts (
                    chat_id INTEGER PRIMARY KEY,
                    system_prompt TEXT,
                    last_interaction DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)

            await db.execute("""
                CREATE INDEX IF NOT EXISTS idx_chat_id ON messages(chat_id)
            """)

            await db.execute("""
                CREATE INDEX IF NOT EXISTS idx_timestamp ON messages(timestamp)
            """)

            await db.commit()

    async def add_message(
        self,
        chat_id: int,
        user_id: int,
        message_id: int,
        role: str,
        content: str
    ):
        """Add a message to the conversation history."""
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(
                """
                INSERT INTO messages (chat_id, user_id, message_id, role, content)
                VALUES (?, ?, ?, ?, ?)
                """,
                (chat_id, user_id, message_id, role, content)
            )
            await db.commit()

    async def get_recent_messages(
        self,
        chat_id: int,
        limit: int = 20
    ) -> List[Dict[str, str]]:
        """Get recent messages for a chat formatted for OpenAI API."""
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute(
                """
                SELECT role, content FROM messages
                WHERE chat_id = ?
                ORDER BY timestamp DESC
                LIMIT ?
                """,
                (chat_id, limit)
            ) as cursor:
                rows = await cursor.fetchall()
                messages = [
                    {"role": row["role"], "content": row["content"]}
                    for row in reversed(rows)
                ]
                return messages

    async def get_system_prompt(self, chat_id: int) -> Optional[str]:
        """Get the system prompt for a chat."""
        async with aiosqlite.connect(self.db_path) as db:
            async with db.execute(
                "SELECT system_prompt FROM chat_contexts WHERE chat_id = ?",
                (chat_id,)
            ) as cursor:
                row = await cursor.fetchone()
                return row[0] if row else None

    async def set_system_prompt(self, chat_id: int, system_prompt: str):
        """Set or update the system prompt for a chat."""
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(
                """
                INSERT INTO chat_contexts (chat_id, system_prompt)
                VALUES (?, ?)
                ON CONFLICT(chat_id) DO UPDATE SET
                    system_prompt = excluded.system_prompt,
                    last_interaction = CURRENT_TIMESTAMP
                """,
                (chat_id, system_prompt)
            )
            await db.commit()

    async def clear_history(self, chat_id: int):
        """Clear conversation history for a specific chat."""
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(
                "DELETE FROM messages WHERE chat_id = ?",
                (chat_id,)
            )
            await db.commit()

    async def get_chat_stats(self, chat_id: int) -> Dict[str, int]:
        """Get statistics for a chat."""
        async with aiosqlite.connect(self.db_path) as db:
            async with db.execute(
                """
                SELECT 
                    COUNT(*) as total_messages,
                    SUM(CASE WHEN role = 'user' THEN 1 ELSE 0 END) as user_messages,
                    SUM(CASE WHEN role = 'assistant' THEN 1 ELSE 0 END) as bot_messages
                FROM messages
                WHERE chat_id = ?
                """,
                (chat_id,)
            ) as cursor:
                row = await cursor.fetchone()
                return {
                    "total_messages": row[0] or 0,
                    "user_messages": row[1] or 0,
                    "bot_messages": row[2] or 0
                }


history_manager = HistoryManager()
