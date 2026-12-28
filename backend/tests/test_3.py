from fastapi.testclient import TestClient
from app.agents.designer import ChallengeDesigner
from app.agents.evaluator import Evaluator
from app.db.database import DatabaseConnection
from app.db.question_bank import QuestionBank
from app.engine.dice import DiceService
from app.guardrails.decorators import FormatCheckDecorator, NoSpoilerDecorator, QuestionIntegrityDecorator
from app.llm.base import LLMClient
from app.llm.mock import MockLLMClient
from app.main import create_app
from app.models.game_models import Difficulty


class _FixedDice(DiceService):
    def __init__(self, value: int) -> None:
        super().__init__(seed=0)
        self._value = value

    def roll_d20(self, bonus: int = 0) -> tuple[int, int]:
        total = max(1, min(20, self._value + bonus))
        return self._value, total

    def roll_damage(self, strength: int = 0) -> tuple[int, int]:
        return self._value, self._value + strength


class _FailingLLM(LLMClient):
    def generate(self, prompt: str, system: str = "") -> str:
        raise RuntimeError("Simulated Groq outage")


def _seed_mercurio_bank() -> None:
    DatabaseConnection.reset_instance()
    db = DatabaseConnection.get_instance(":memory:")
    bank = QuestionBank(db)
    for diff in (Difficulty.EASY, Difficulty.HARD):
        bank.add_question(
            text="Qual è il pianeta più vicino al Sole?",
            options=["Venere", "Mercurio", "Marte", "Terra"],
            correct_index=1,
            difficulty=diff,
            topic="Test",
            explanation="Mercurio è il primo pianeta del sistema solare.",
        )


def test_designer_blocks_spoiler_and_keeps_question_intact():
    _seed_mercurio_bank()
    leaky_designer = QuestionIntegrityDecorator(
        NoSpoilerDecorator(
            ChallengeDesigner(MockLLMClient(reply="Psst, la risposta è Mercurio!")),
            fallback="",
        )
    )
    app = create_app(db_path=":memory:", designer=leaky_designer, dice_service=_FixedDice(5))
    with TestClient(app) as client:
        game_id = client.post("/api/game/start", json={"character_class": "knight"}).json()["game_id"]
        roll_data = client.post(f"/api/game/{game_id}/roll").json()
        state = roll_data["state"]
        assert "mercurio" not in state["challenge_intro"].lower()
        assert state["current_question"]["options"] == ["Venere", "Mercurio", "Marte", "Terra"]
    DatabaseConnection.reset_instance()


def test_evaluator_returns_feedback_with_correct_answer():
    _seed_mercurio_bank()
    evaluator = FormatCheckDecorator(
        Evaluator(MockLLMClient(reply="Esatto! La risposta giusta era Mercurio.")),
        fallback="Fallback.",
    )
    app = create_app(db_path=":memory:", evaluator=evaluator, dice_service=_FixedDice(5))
    with TestClient(app) as client:
        game_id = client.post("/api/game/start", json={"character_class": "knight"}).json()["game_id"]
        client.post(f"/api/game/{game_id}/roll")
        ans = client.post(f"/api/game/{game_id}/answer", json={"chosen_option": 1}).json()
        assert ans["feedback"] == "Esatto! La risposta giusta era Mercurio."
        assert ans["state"]["challenge_intro"] == ""
    DatabaseConnection.reset_instance()


def test_evaluator_error_falls_back_to_db_explanation():
    _seed_mercurio_bank()
    failing_evaluator = FormatCheckDecorator(Evaluator(_FailingLLM()), fallback="Fallback.")
    app = create_app(db_path=":memory:", evaluator=failing_evaluator, dice_service=_FixedDice(5))
    with TestClient(app) as client:
        game_id = client.post("/api/game/start", json={"character_class": "knight"}).json()["game_id"]
        client.post(f"/api/game/{game_id}/roll")
        ans = client.post(f"/api/game/{game_id}/answer", json={"chosen_option": 1}).json()
        assert ans["feedback"] == "Mercurio è il primo pianeta del sistema solare."
    DatabaseConnection.reset_instance()


def test_branch_requires_four_events_before_boss():
    DatabaseConnection.reset_instance()
    app = create_app(db_path=":memory:", dice_service=_FixedDice(5))
    with TestClient(app) as client:
        game_id = client.post("/api/game/start", json={"character_class": "knight"}).json()["game_id"]
        for step in range(6):
            client.post(f"/api/game/{game_id}/roll")
            state = client.post(f"/api/game/{game_id}/answer", json={"chosen_option": 1}).json()["state"]
            assert state["in_boss_fight"] is False, f"Boss triggered too early at step {step + 1}"

        # 7° evento (4° del ramo) -> ingresso dal Boss
        roll_data = client.post(f"/api/game/{game_id}/roll").json()
        q_id = roll_data["state"]["current_question"]["id"]
        correct_idx = app.state.orchestrator.question_bank.get_by_id(q_id).correct_index
        state = client.post(f"/api/game/{game_id}/answer", json={"chosen_option": correct_idx}).json()["state"]
        assert state["in_boss_fight"] is True
    DatabaseConnection.reset_instance()
