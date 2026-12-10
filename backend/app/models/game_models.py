from __future__ import annotations
from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class Difficulty(str, Enum):
    EASY = "easy"
    HARD = "hard"


class Storyline(str, Enum):
    COMMON = "common"
    DARK_SWAMP = "dark_swamp"
    ENCHANTED_FOREST = "enchanted_forest"
    MOUNTAIN_FORTRESS = "mountain_fortress"


class EventResolution(str, Enum):
    PASSED_BY_ROLL = "passed_by_roll"
    QUESTION_REQUIRED = "question_required"


@dataclass
class Question:
    id: int
    text: str
    options: list[str]
    correct_index: int
    difficulty: Difficulty
    topic: str
    explanation: str

    def is_correct(self, option: int) -> bool:
        return option == self.correct_index


@dataclass
class Event:
    id: int
    number: int  # Numero target sul d20 (1..20)
    title: str
    storyline: Storyline
    image_key: str


@dataclass
class AnswerRecord:
    question_id: int
    difficulty: Difficulty
    chosen_option: int
    is_correct: bool


@dataclass
class GameState:
    game_id: str
    character_class: str
    health: int
    max_health: int
    luck: int
    strength: int
    ability_used: bool = False
    current_storyline: Storyline = Storyline.COMMON
    tile_index: int = 0
    common_events_passed: int = 0
    score: int = 0
    asked_question_ids: set[int] = field(default_factory=set)
    answer_history: list[AnswerRecord] = field(default_factory=list)
    current_event: Optional[Event] = None
    current_question: Optional[Question] = None
    last_roll: Optional[int] = None
    boss_hp: int = 40
    boss_questions_left: int = 5
    is_finished: bool = False
    victory: bool = False