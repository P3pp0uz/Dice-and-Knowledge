from __future__ import annotations
from abc import ABC, abstractmethod
from datetime import datetime, timezone
import logging
from typing import Any
from app.characters.character import Character
from app.models.game_models import GameState

logger = logging.getLogger("dice_and_knowledge.session")


class GameObserver(ABC):
    @abstractmethod
    def update(self, game_id: str, event_type: str, payload: dict[str, Any]) -> None:
        """Riceve una notifica ogni volta che cambia lo stato della sessione."""


class InteractionLogger(GameObserver):
    def __init__(self) -> None:
        self.logs: list[dict[str, Any]] = []

    def update(self, game_id: str, event_type: str, payload: dict[str, Any]) -> None:
        entry = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "game_id": game_id,
            "event_type": event_type,
            "payload": payload,
        }
        self.logs.append(entry)
        logger.info("[%s] %s -> %s", game_id, event_type, payload)


class GameSession:
    """Subject del pattern Observer: avvolge GameState, Character e narrazione corrente."""

    def __init__(self, state: GameState, character: Character) -> None:
        self.state = state
        self.character = character
        self.in_boss_fight: bool = False
        self.last_narration: str = ""
        self._observers: list[GameObserver] = []
        self.last_narration: str = ""
        self.last_challenge_intro: str = ""


    def attach(self, observer: GameObserver) -> None:
        if observer not in self._observers:
            self._observers.append(observer)

    def detach(self, observer: GameObserver) -> None:
        if observer in self._observers:
            self._observers.remove(observer)

    def notify(self, event_type: str, payload: dict[str, Any]) -> None:
        for observer in self._observers:
            observer.update(self.state.game_id, event_type, payload)
