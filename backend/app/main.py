from __future__ import annotations
from contextlib import asynccontextmanager
import logging
import os
from typing import Optional
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.agents.base import Agent
from app.agents.designer import ChallengeDesigner
from app.agents.evaluator import Evaluator
from app.agents.narrator import Narrator
from app.db.database import DatabaseConnection
from app.db.question_bank import QuestionBank
from app.db.seed_questions import seed_default_questions
from app.engine.dice import DiceService
from app.engine.observer import GameSession
from app.engine.orchestrator import GameOrchestrator
from app.guardrails.decorators import (
    FormatCheckDecorator,
    NoSpoilerDecorator,
    QuestionIntegrityDecorator,
)
from app.llm.groq_adapter import GroqAdapter
from app.llm.logging_client import LoggingLLMClient
from app.llm.mock import MockLLMClient
from app.schemas import (
    AbilityResponse,
    AnswerRequest,
    AnswerResponse,
    EventDTO,
    GameStateDTO,
    QuestionPublicDTO,
    RollResponse,
    StartGameRequest,
)

logging.basicConfig(level=logging.INFO)


def _build_default_agents(use_groq: bool) -> tuple[Agent, Agent, Agent]:
    if use_groq:
        shared_llm = GroqAdapter()
        narrator_llm = shared_llm
        designer_llm = shared_llm
        evaluator_llm = shared_llm
    else:
        narrator_llm = MockLLMClient(
            reply="L'avventura inizia! Tira il dado per affrontare il prossimo evento."
        )
        designer_llm = MockLLMClient(
            reply="Una prova d'ingegno ti sbarra la strada: scegli con attenzione!"
        )
        evaluator_llm = MockLLMClient(
            reply="Ben fatto per averci provato! Controlla la spiegazione qui sotto."
        )

    # Registro delle chiamate AI: ogni telefono viene avvolto dal registratore
    narrator_llm = LoggingLLMClient(narrator_llm, "narrator")
    designer_llm = LoggingLLMClient(designer_llm, "designer")
    evaluator_llm = LoggingLLMClient(evaluator_llm, "evaluator")

    narrator = FormatCheckDecorator(
        NoSpoilerDecorator(Narrator(narrator_llm), fallback="Il viaggio prosegue nell'ignoto."),
        fallback="Il viaggio prosegue nell'ignoto.",
    )
    designer = QuestionIntegrityDecorator(
        NoSpoilerDecorator(ChallengeDesigner(designer_llm), fallback="")
    )
    evaluator = FormatCheckDecorator(
        Evaluator(evaluator_llm),
        fallback="Controlla la spiegazione qui sotto per ripassare il concetto.",
    )
    return narrator, designer, evaluator


def _serialize_session(session: GameSession) -> GameStateDTO:
    s = session.state
    event_dto = (
        EventDTO(
            id=s.current_event.id,
            number=s.current_event.number,
            title=s.current_event.title,
            storyline=s.current_event.storyline.value,
            image_key=s.current_event.image_key,
        )
        if s.current_event
        else None
    )
    question_dto = (
        QuestionPublicDTO(
            id=s.current_question.id,
            text=s.current_question.text,
            options=s.current_question.options,
            difficulty=s.current_question.difficulty.value,
            topic=s.current_question.topic,
        )
        if s.current_question
        else None
    )
    return GameStateDTO(
        game_id=s.game_id,
        character_class=s.character_class,
        health=s.health,
        max_health=s.max_health,
        luck=s.luck,
        strength=s.strength,
        ability_used=s.ability_used,
        current_storyline=s.current_storyline.value,
        tile_index=s.tile_index,
        common_events_passed=s.common_events_passed,
        score=s.score,
        last_roll=s.last_roll,
        boss_hp=s.boss_hp,
        boss_questions_left=s.boss_questions_left,
        in_boss_fight=session.in_boss_fight,
        is_finished=s.is_finished,
        victory=s.victory,
        narration=session.last_narration,
        challenge_intro=session.last_challenge_intro,
        current_event=event_dto,
        current_question=question_dto,
    )


def create_app(
    db_path: Optional[str] = None,
    narrator: Optional[Agent] = None,
    designer: Optional[Agent] = None,
    evaluator: Optional[Agent] = None,
    dice_service: Optional[DiceService] = None,
) -> FastAPI:
    resolved_db_path = db_path or os.getenv("DB_PATH", "data/dice_knowledge.db")
    db = DatabaseConnection.get_instance(resolved_db_path)
    bank = QuestionBank(db)
    seed_default_questions(bank)

    # Evita chiamate reali a Groq nei test quando uno o più agenti vengono iniettati manualmente
    custom_agent_injected = any(agent is not None for agent in (narrator, designer, evaluator))
    use_groq = bool(os.getenv("GROQ_API_KEY")) and not custom_agent_injected
    default_narrator, default_designer, default_evaluator = _build_default_agents(use_groq=use_groq)

    orchestrator = GameOrchestrator(
        question_bank=bank,
        dice_service=dice_service,
        narrator=narrator or default_narrator,
        designer=designer or default_designer,
        evaluator=evaluator or default_evaluator,
    )

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        yield

    app = FastAPI(title="Dice & Knowledge API", version="0.3.0", lifespan=lifespan)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.state.orchestrator = orchestrator

    @app.get("/health")
    def health():
        return {"status": "ok"}

    @app.post("/api/game/start", response_model=GameStateDTO)
    def start_game(req: StartGameRequest):
        try:
            session = orchestrator.start_game(req.character_class)
            return _serialize_session(session)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))

    @app.get("/api/game/{game_id}", response_model=GameStateDTO)
    def get_game(game_id: str):
        try:
            session = orchestrator.get_session(game_id)
            return _serialize_session(session)
        except KeyError as exc:
            raise HTTPException(status_code=404, detail=str(exc))

    @app.post("/api/game/{game_id}/roll", response_model=RollResponse)
    def roll_dice(game_id: str):
        try:
            res = orchestrator.roll_dice(game_id)
            return RollResponse(
                raw_roll=res["raw_roll"],
                total_roll=res["total_roll"],
                resolution=res["resolution"],
                state=_serialize_session(res["session"]),
            )
        except KeyError as exc:
            raise HTTPException(status_code=404, detail=str(exc))
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))

    @app.post("/api/game/{game_id}/answer", response_model=AnswerResponse)
    def submit_answer(game_id: str, req: AnswerRequest):
        try:
            res = orchestrator.submit_answer(game_id, req.chosen_option)
            return AnswerResponse(
                is_correct=res["is_correct"],
                correct_index=res["correct_index"],
                explanation=res["explanation"],
                feedback=res["feedback"],
                damage_dealt=res["damage_dealt"],
                state=_serialize_session(res["session"]),
            )
        except KeyError as exc:
            raise HTTPException(status_code=404, detail=str(exc))
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))

    @app.post("/api/game/{game_id}/ability", response_model=AbilityResponse)
    def use_ability(game_id: str):
        try:
            res = orchestrator.use_special_ability(game_id)
            return AbilityResponse(
                ability_result=res["ability_result"],
                state=_serialize_session(res["session"]),
            )
        except KeyError as exc:
            raise HTTPException(status_code=404, detail=str(exc))
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))

    return app


app = create_app()