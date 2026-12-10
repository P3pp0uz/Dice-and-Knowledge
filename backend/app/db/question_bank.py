from __future__ import annotations
import json
from typing import Optional
from app.db.database import DatabaseConnection
from app.models.game_models import Difficulty, Question


class QuestionBank:
    def __init__(self, db: Optional[DatabaseConnection] = None) -> None:
        self._db = db or DatabaseConnection.get_instance()
        self._init_schema()

    def _init_schema(self) -> None:
        self._db.execute(
            """
            CREATE TABLE IF NOT EXISTS questions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                options_json TEXT NOT NULL,
                correct_index INTEGER NOT NULL,
                difficulty TEXT NOT NULL,
                topic TEXT NOT NULL,
                explanation TEXT NOT NULL
            )
            """
        )
        self._db.commit()

    def add_question(
        self,
        text: str,
        options: list[str],
        correct_index: int,
        difficulty: Difficulty,
        topic: str,
        explanation: str,
    ) -> int:
        if len(options) != 4:
            raise ValueError("Each question must have exactly 4 options.")
        if not (0 <= correct_index < 4):
            raise ValueError("correct_index must be between 0 and 3.")
        cursor = self._db.execute(
            """
            INSERT INTO questions (text, options_json, correct_index, difficulty, topic, explanation)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (text, json.dumps(options), correct_index, difficulty.value, topic, explanation),
        )
        self._db.commit()
        return int(cursor.lastrowid)

    def _row_to_question(self, row) -> Question:
        return Question(
            id=int(row["id"]),
            text=str(row["text"]),
            options=list(json.loads(row["options_json"])),
            correct_index=int(row["correct_index"]),
            difficulty=Difficulty(row["difficulty"]),
            topic=str(row["topic"]),
            explanation=str(row["explanation"]),
        )

    def get_by_id(self, question_id: int) -> Optional[Question]:
        cursor = self._db.execute("SELECT * FROM questions WHERE id = ?", (question_id,))
        row = cursor.fetchone()
        return self._row_to_question(row) if row else None

    def get_question(
        self,
        difficulty: Difficulty,
        exclude: Optional[set[int]] = None,
        topic: Optional[str] = None,
    ) -> Optional[Question]:
        exclude = exclude or set()
        query = "SELECT * FROM questions WHERE difficulty = ?"
        params: list = [difficulty.value]

        if topic:
            query += " AND topic = ?"
            params.append(topic)

        if exclude:
            placeholders = ",".join("?" for _ in exclude)
            query += f" AND id NOT IN ({placeholders})"
            params.extend(exclude)

        query += " ORDER BY id ASC LIMIT 1"
        cursor = self._db.execute(query, tuple(params))
        row = cursor.fetchone()
        return self._row_to_question(row) if row else None