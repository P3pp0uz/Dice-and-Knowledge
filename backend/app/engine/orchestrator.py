from __future__ import annotations
import logging
from typing import Any, Optional
import uuid
from app.agents.base import AgentContext
from app.agents.narrator import Narrator
from app.characters.character import GameSetup
from app.db.question_bank import QuestionBank
from app.engine.dice import DiceService
from app.engine.events import get_event_for_step
from app.engine.observer import GameSession, InteractionLogger
from app.engine.rules import RulesEngine
from app.models.game_models import (
    AnswerRecord,
    Difficulty,
    Event,
    EventResolution,
    GameState,
    Storyline,
)

logger = logging.getLogger("dice_and_knowledge.orchestrator")

_CLASS_LABELS_IT: dict[str, str] = {
    "mage": "Mago",
    "knight": "Cavaliere",
    "archer": "Arciere",
    "thief": "Ladro",
}

_STORYLINE_LABELS_IT: dict[Storyline, str] = {
    Storyline.COMMON: "Sentiero Comune",
    Storyline.DARK_SWAMP: "Palude Oscura",
    Storyline.ENCHANTED_FOREST: "Bosco Incantato",
    Storyline.MOUNTAIN_FORTRESS: "Fortezza di Montagna",
}


class GameOrchestrator:
    """Facade che coordina regole, dado, domande, abilità, observer e agente Narratore."""

    def __init__(
        self,
        question_bank: QuestionBank,
        rules_engine: Optional[RulesEngine] = None,
        dice_service: Optional[DiceService] = None,
        logger_observer: Optional[InteractionLogger] = None,
        narrator: Optional[Narrator] = None,
    ) -> None:
        self.question_bank = question_bank
        self.rules_engine = rules_engine or RulesEngine()
        self.dice_service = dice_service or DiceService()
        self.game_setup = GameSetup()
        self.logger = logger_observer or InteractionLogger()
        self.narrator = narrator
        self._sessions: dict[str, GameSession] = {}

    def get_session(self, game_id: str) -> GameSession:
        session = self._sessions.get(game_id)
        if session is None:
            raise KeyError(f"Game session '{game_id}' not found.")
        return session

    def _narrate(self, state: GameState, event: Event, roll: Optional[int] = None) -> str:
        fallback = (
            f"Hai tirato {roll} davanti a: {event.title}."
            if roll is not None
            else f"Ti trovi davanti a: {event.title}."
        )
        if self.narrator is None:
            return fallback

        context = AgentContext(
            character_class=_CLASS_LABELS_IT.get(
                state.character_class.lower(), state.character_class
            ),
            storyline=_STORYLINE_LABELS_IT.get(
                state.current_storyline, state.current_storyline.value
            ),
            event=event.title,
            roll=roll,
        )
        try:
            text = self.narrator.run(context)
            return (text or "").strip() or fallback
        except Exception as exc:
            logger.warning("Narrator fallback activated for game %s: %s", state.game_id, exc)
            return fallback

    def start_game(self, character_class: str) -> GameSession:
        character = self.game_setup.new_character(character_class)
        game_id = str(uuid.uuid4())[:8]
        first_event = get_event_for_step(Storyline.COMMON, tile_index=0, in_boss_fight=False)

        state = GameState(
            game_id=game_id,
            character_class=character.name,
            health=character.health,
            max_health=character.health,
            luck=character.luck,
            strength=character.strength,
            current_storyline=Storyline.COMMON,
            tile_index=0,
            current_event=first_event,
        )
        session = GameSession(state=state, character=character)
        session.attach(self.logger)
        session.last_narration = self._narrate(state, first_event)
        self._sessions[game_id] = session

        session.notify("GAME_STARTED", {"character": character.name, "health": character.health})
        return session

    def _draw_question(self, state: GameState, preferred: Difficulty):
        q = self.question_bank.get_question(preferred, exclude=state.asked_question_ids)
        if q is None:
            fallback = Difficulty.EASY if preferred == Difficulty.HARD else Difficulty.HARD
            q = self.question_bank.get_question(fallback, exclude=state.asked_question_ids)
        if q is None:
            raise RuntimeError("No more unasked questions available in QuestionBank.")
        state.asked_question_ids.add(q.id)
        state.current_question = q
        return q

    def _advance_tile(self, session: GameSession) -> None:
        state = session.state
        if session.in_boss_fight:
            return

        if state.tile_index < 2:
            state.tile_index += 1
        elif state.current_storyline == Storyline.COMMON:
            chosen_story = self.rules_engine.choose_storyline(state)
            state.current_storyline = chosen_story
            state.tile_index = 0
            session.notify("STORYLINE_CHOSEN", {"storyline": chosen_story.value})
        else:
            session.in_boss_fight = True
            state.tile_index = 3
            session.notify("BOSS_ENCOUNTER_STARTED", {"boss_hp": state.boss_hp})

        state.current_event = get_event_for_step(
            state.current_storyline, state.tile_index, session.in_boss_fight
        )
        if session.in_boss_fight:
            session.last_narration = self._narrate(state, state.current_event)

    def roll_dice(self, game_id: str) -> dict[str, Any]:
        session = self.get_session(game_id)
        state = session.state

        if state.is_finished:
            raise ValueError("Game is already finished.")
        if state.current_question is not None:
            raise ValueError("You must answer the current question before rolling again.")

        event = get_event_for_step(state.current_storyline, state.tile_index, session.in_boss_fight)
        state.current_event = event

        raw_roll, total_roll = self.dice_service.roll_d20(bonus=state.luck)
        state.last_roll = total_roll
        session.last_narration = self._narrate(state, event, roll=total_roll)

        if session.in_boss_fight:
            diff = Difficulty.HARD if total_roll <= 10 else Difficulty.EASY
            question = self._draw_question(state, diff)
            session.notify(
                "BOSS_QUESTION_TRIGGERED",
                {"raw_roll": raw_roll, "total_roll": total_roll, "question_id": question.id},
            )
            return {
                "raw_roll": raw_roll,
                "total_roll": total_roll,
                "resolution": EventResolution.QUESTION_REQUIRED.value,
                "in_boss_fight": True,
                "session": session,
            }

        resolution, difficulty = self.rules_engine.resolve_event(total_roll, event)
        if resolution == EventResolution.PASSED_BY_ROLL:
            state.score += 100
            if state.current_storyline == Storyline.COMMON:
                state.common_events_passed += 1
            session.notify("EVENT_PASSED_BY_ROLL", {"event": event.title, "roll": total_roll})
            self._advance_tile(session)
            return {
                "raw_roll": raw_roll,
                "total_roll": total_roll,
                "resolution": resolution.value,
                "in_boss_fight": session.in_boss_fight,
                "session": session,
            }

        assert difficulty is not None
        question = self._draw_question(state, difficulty)
        session.notify(
            "QUESTION_TRIGGERED",
            {
                "event": event.title,
                "roll": total_roll,
                "difficulty": difficulty.value,
                "question_id": question.id,
            },
        )
        return {
            "raw_roll": raw_roll,
            "total_roll": total_roll,
            "resolution": resolution.value,
            "in_boss_fight": session.in_boss_fight,
            "session": session,
        }

    def submit_answer(self, game_id: str, chosen_option: int) -> dict[str, Any]:
        session = self.get_session(game_id)
        state = session.state

        if state.is_finished:
            raise ValueError("Game is already finished.")
        if state.current_question is None:
            raise ValueError("There is no active question to answer.")

        question = state.current_question
        if not (0 <= chosen_option < len(question.options)):
            raise ValueError(f"Option index must be between 0 and {len(question.options) - 1}.")

        is_correct = question.is_correct(chosen_option)
        state.answer_history.append(
            AnswerRecord(
                question_id=question.id,
                difficulty=question.difficulty,
                chosen_option=chosen_option,
                is_correct=is_correct,
            )
        )
        state.current_question = None
        damage_dealt = 0

        if session.in_boss_fight:
            state.boss_questions_left -= 1
            if is_correct:
                _, damage_dealt = self.dice_service.roll_damage(strength=state.strength)
                state.boss_hp = max(0, state.boss_hp - damage_dealt)
                state.score += 200 + (damage_dealt * 5)
                session.notify("BOSS_DAMAGED", {"damage": damage_dealt, "boss_hp": state.boss_hp})
            else:
                state.health = max(0, state.health - 1)
                session.notify("PLAYER_DAMAGED_BY_BOSS", {"health": state.health})

            if state.health <= 0:
                state.is_finished = True
                state.victory = False
                session.notify("GAME_OVER", {"reason": "defeated_by_boss"})
            elif state.boss_hp <= 0:
                state.is_finished = True
                state.victory = True
                state.score += 500
                session.notify("VICTORY", {"score": state.score})
            elif state.boss_questions_left <= 0:
                state.is_finished = True
                state.victory = False
                session.notify("GAME_OVER", {"reason": "boss_survived_5_rounds"})
        else:
            if is_correct:
                state.score += 150 if question.difficulty == Difficulty.HARD else 100
                if state.current_storyline == Storyline.COMMON:
                    state.common_events_passed += 1
                session.notify("ANSWER_CORRECT", {"question_id": question.id, "score": state.score})
            else:
                state.health = max(0, state.health - 1)
                session.notify("ANSWER_WRONG", {"question_id": question.id, "health": state.health})
                if state.health <= 0:
                    state.is_finished = True
                    state.victory = False
                    session.notify("GAME_OVER", {"reason": "out_of_health"})

            if not state.is_finished:
                self._advance_tile(session)

        return {
            "is_correct": is_correct,
            "correct_index": question.correct_index,
            "explanation": question.explanation,
            "damage_dealt": damage_dealt,
            "in_boss_fight": session.in_boss_fight,
            "session": session,
        }

    def use_special_ability(self, game_id: str) -> dict[str, Any]:
        session = self.get_session(game_id)
        state = session.state

        if state.is_finished:
            raise ValueError("Game is already finished.")

        ctx: dict[str, Any] = {}
        if state.current_question is not None:
            ctx["correct_index"] = state.current_question.correct_index
            ctx["options_count"] = len(state.current_question.options)

        if state.character_class.lower() in ("archer", "thief") and state.current_question is None:
            raise ValueError("Active ability can only be used while facing a question.")

        result = session.character.use_ability(ctx)
        state.ability_used = session.character.ability_used

        if result.get("event_skipped"):
            state.current_question = None
            if not session.in_boss_fight and state.current_storyline == Storyline.COMMON:
                state.common_events_passed += 1
            if not session.in_boss_fight:
                self._advance_tile(session)

        session.notify("ABILITY_USED", result)
        return {"ability_result": result, "in_boss_fight": session.in_boss_fight, "session": session}
