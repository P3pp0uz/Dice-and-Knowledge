from __future__ import annotations
from abc import ABC, abstractmethod
from typing import Optional
from app.models.game_models import (
    AnswerRecord,
    Difficulty,
    Event,
    EventResolution,
    GameState,
    Storyline,
)


class DifficultyStrategy(ABC):
    @abstractmethod
    def choose(self, roll: int, event: Event) -> tuple[EventResolution, Optional[Difficulty]]:
        """Decide se l'evento è superato dal dado o quale difficoltà di domanda serve."""


class ThresholdDifficultyStrategy(DifficultyStrategy):
    def __init__(self, hard_max: int = 10) -> None:
        self.hard_max = hard_max

    def choose(self, roll: int, event: Event) -> tuple[EventResolution, Optional[Difficulty]]:
        if roll == event.number:
            return EventResolution.PASSED_BY_ROLL, None
        if roll <= self.hard_max:
            return EventResolution.QUESTION_REQUIRED, Difficulty.HARD
        return EventResolution.QUESTION_REQUIRED, Difficulty.EASY


class AdaptiveDifficultyStrategy(DifficultyStrategy):
    def __init__(self, history: list[AnswerRecord], base_hard_max: int = 10) -> None:
        self.history = history
        self.base_hard_max = base_hard_max

    def choose(self, roll: int, event: Event) -> tuple[EventResolution, Optional[Difficulty]]:
        if roll == event.number:
            return EventResolution.PASSED_BY_ROLL, None
        # Se lo studente ha sbagliato le ultime 2 risposte, abbassa la soglia delle domande difficili
        recent_wrong = sum(1 for r in self.history[-2:] if not r.is_correct)
        adjusted_hard_max = max(4, self.base_hard_max - (3 * recent_wrong))
        if roll <= adjusted_hard_max:
            return EventResolution.QUESTION_REQUIRED, Difficulty.HARD
        return EventResolution.QUESTION_REQUIRED, Difficulty.EASY


class StorylineStrategy(ABC):
    @abstractmethod
    def choose(self, state: GameState) -> Storyline:
        """Sceglie la storia al bivio dopo i 3 eventi comuni."""


class EventsPassedStorylineStrategy(StorylineStrategy):
    def choose(self, state: GameState) -> Storyline:
        if state.common_events_passed <= 1:
            return Storyline.DARK_SWAMP
        if state.common_events_passed == 2:
            return Storyline.ENCHANTED_FOREST
        return Storyline.MOUNTAIN_FORTRESS


class RulesEngine:
    def __init__(
        self,
        difficulty: Optional[DifficultyStrategy] = None,
        storyline: Optional[StorylineStrategy] = None,
    ) -> None:
        self._difficulty: DifficultyStrategy = difficulty or ThresholdDifficultyStrategy()
        self._storyline: StorylineStrategy = storyline or EventsPassedStorylineStrategy()

    def set_difficulty_strategy(self, strategy: DifficultyStrategy) -> None:
        self._difficulty = strategy

    def set_storyline_strategy(self, strategy: StorylineStrategy) -> None:
        self._storyline = strategy

    def resolve_event(
        self, roll: int, event: Event
    ) -> tuple[EventResolution, Optional[Difficulty]]:
        return self._difficulty.choose(roll, event)

    def choose_storyline(self, state: GameState) -> Storyline:
        return self._storyline.choose(state)