from __future__ import annotations
from typing import Any, Optional
from pydantic import BaseModel, Field


class StartGameRequest(BaseModel):
    character_class: str = Field(..., examples=["mage", "knight", "archer", "thief"])


class AnswerRequest(BaseModel):
    chosen_option: int = Field(..., ge=0, le=3)


class EventDTO(BaseModel):
    id: int
    number: int
    title: str
    storyline: str
    image_key: str


class QuestionPublicDTO(BaseModel):
    id: int
    text: str
    options: list[str]
    difficulty: str
    topic: str


class GameStateDTO(BaseModel):
    game_id: str
    character_class: str
    health: int
    max_health: int
    luck: int
    strength: int
    ability_used: bool
    current_storyline: str
    tile_index: int
    common_events_passed: int
    score: int
    last_roll: Optional[int]
    boss_hp: int
    boss_questions_left: int
    in_boss_fight: bool
    is_finished: bool
    victory: bool
    narration: str = ""
    challenge_intro: str = ""
    current_event: Optional[EventDTO]
    current_question: Optional[QuestionPublicDTO]


class RollResponse(BaseModel):
    raw_roll: int
    total_roll: int
    resolution: str
    state: GameStateDTO


class AnswerResponse(BaseModel):
    is_correct: bool
    correct_index: int
    explanation: str
    feedback: str = ""
    damage_dealt: int
    state: GameStateDTO


class AbilityResponse(BaseModel):
    ability_result: dict[str, Any]
    state: GameStateDTO
