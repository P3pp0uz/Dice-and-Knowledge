from __future__ import annotations
import os
import sqlite3
from threading import Lock
from typing import Any, Optional


class DatabaseConnection:
    _instance: Optional[DatabaseConnection] = None
    _lock: Lock = Lock()

    def __init__(self, db_path: str = "data/dice_knowledge.db") -> None:
        if DatabaseConnection._instance is not None:
            raise RuntimeError(
                "DatabaseConnection is a Singleton. Use DatabaseConnection.get_instance()."
            )
        if db_path != ":memory:":
            parent = os.path.dirname(db_path)
            if parent:
                os.makedirs(parent, exist_ok=True)
        self.db_path = db_path
        self.connection = sqlite3.connect(db_path, check_same_thread=False)
        self.connection.row_factory = sqlite3.Row

    @classmethod
    def get_instance(cls, db_path: str = "data/dice_knowledge.db") -> DatabaseConnection:
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = cls(db_path)
        return cls._instance

    @classmethod
    def reset_instance(cls) -> None:
        """Chiude la connessione corrente e resetta il Singleton (usato nei test)."""
        with cls._lock:
            if cls._instance is not None:
                cls._instance.connection.close()
                cls._instance = None

    def execute(self, query: str, params: tuple[Any, ...] = ()) -> sqlite3.Cursor:
        cursor = self.connection.cursor()
        cursor.execute(query, params)
        return cursor

    def commit(self) -> None:
        self.connection.commit()