import pytest
from fastapi.testclient import TestClient
from app.agents.narrator import Narrator
from app.db.database import DatabaseConnection
from app.engine.dice import DiceService
from app.llm.base import LLMClient
from app.llm.mock import MockLLMClient
from app.main import create_app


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


@pytest.fixture
def client():
    DatabaseConnection.reset_instance()
    mock_narrator = Narrator(MockLLMClient(reply="Una scena epica ti attende."))
    app = create_app(db_path=":memory:", narrator=mock_narrator, dice_service=_FixedDice(5))
    with TestClient(app) as c:
        yield c
    DatabaseConnection.reset_instance()


def test_health_endpoint(client: TestClient):
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"status": "ok"}


def test_full_game_api_flow_and_observer(client: TestClient):
    start_res = client.post("/api/game/start", json={"character_class": "knight"})
    assert start_res.status_code == 200
    state = start_res.json()
    game_id = state["game_id"]
    assert state["health"] == 6
    assert state["strength"] == 3
    assert state["current_storyline"] == "common"
    assert state["narration"] == "Una scena epica ti attende."

    for _ in range(7):
        roll_res = client.post(f"/api/game/{game_id}/roll")
        assert roll_res.status_code == 200
        roll_data = roll_res.json()
        assert roll_data["resolution"] == "question_required"
        state = roll_data["state"]
        assert state["current_question"] is not None
        assert "correct_index" not in state["current_question"]

        q_id = state["current_question"]["id"]
        correct_idx = client.app.state.orchestrator.question_bank.get_by_id(q_id).correct_index
        ans_res = client.post(f"/api/game/{game_id}/answer", json={"chosen_option": correct_idx})

        assert ans_res.status_code == 200
        state = ans_res.json()["state"]

    assert state["in_boss_fight"] is True
    assert state["current_storyline"] in {"dark_swamp", "enchanted_forest", "mountain_fortress"}

    event_types = [entry["event_type"] for entry in client.app.state.orchestrator.logger.logs]
    assert "GAME_STARTED" in event_types
    assert "STORYLINE_CHOSEN" in event_types
    assert "BOSS_ENCOUNTER_STARTED" in event_types


def test_thief_shadow_step_ability(client: TestClient):
    start_res = client.post("/api/game/start", json={"character_class": "thief"})
    game_id = start_res.json()["game_id"]

    roll_data = client.post(f"/api/game/{game_id}/roll").json()
    assert roll_data["resolution"] == "question_required"

    ability_res = client.post(f"/api/game/{game_id}/ability")
    assert ability_res.status_code == 200
    body = ability_res.json()
    assert body["ability_result"]["event_skipped"] is True
    assert body["state"]["ability_used"] is True
    assert body["state"]["current_question"] is None
    assert body["state"]["tile_index"] == 1


def test_narrator_error_falls_back_gracefully():
    DatabaseConnection.reset_instance()
    failing_narrator = Narrator(_FailingLLM())
    app = create_app(db_path=":memory:", narrator=failing_narrator, dice_service=_FixedDice(5))
    with TestClient(app) as c:
        res = c.post("/api/game/start", json={"character_class": "mage"})
        assert res.status_code == 200
        "Il Ponte Crollante" in res.json()["narration"]
    DatabaseConnection.reset_instance()
