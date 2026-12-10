import pytest
from app.characters.character import Archer, GameSetup, Knight, Mage, Thief
from app.db.database import DatabaseConnection
from app.db.question_bank import QuestionBank
from app.engine.dice import DiceService
from app.engine.rules import (
    EventsPassedStorylineStrategy,
    RulesEngine,
    ThresholdDifficultyStrategy,
)
from app.models.game_models import Difficulty, Event, EventResolution, GameState, Storyline


@pytest.fixture(autouse=True)
def clean_singleton():
    DatabaseConnection.reset_instance()
    yield
    DatabaseConnection.reset_instance()


def test_character_factory_method():
    setup = GameSetup()
    mage = setup.new_character("mage")
    knight = setup.new_character("knight")
    archer = setup.new_character("archer")
    thief = setup.new_character("thief")

    assert isinstance(mage, Mage) and mage.health == 4 and mage.luck == 2
    assert isinstance(knight, Knight) and knight.health == 6 and knight.strength == 3
    assert isinstance(archer, Archer) and archer.health == 5 and archer.strength == 1
    assert isinstance(thief, Thief) and thief.health == 4

    # Abilità Arciere (1 volta per partita)
    res = archer.use_ability({"correct_index": 2, "options_count": 4})
    assert res["removed_option_index"] != 2
    with pytest.raises(ValueError):
        archer.use_ability({"correct_index": 2, "options_count": 4})


def test_dice_service_reproducibility_with_seed():
    d1 = DiceService(seed=42)
    d2 = DiceService(seed=42)
    rolls1 = [d1.roll_d20(bonus=2) for _ in range(5)]
    rolls2 = [d2.roll_d20(bonus=2) for _ in range(5)]
    assert rolls1 == rolls2


def test_rules_engine_strategies():
    engine = RulesEngine(
        difficulty=ThresholdDifficultyStrategy(hard_max=10),
        storyline=EventsPassedStorylineStrategy(),
    )
    event = Event(id=1, number=15, title="Locked Gate", storyline=Storyline.COMMON, image_key="gate")

    assert engine.resolve_event(15, event) == (EventResolution.PASSED_BY_ROLL, None)
    assert engine.resolve_event(7, event) == (EventResolution.QUESTION_REQUIRED, Difficulty.HARD)
    assert engine.resolve_event(14, event) == (EventResolution.QUESTION_REQUIRED, Difficulty.EASY)

    state = GameState(
        game_id="g1", character_class="Mage", health=4, max_health=4, luck=2, strength=0
    )
    state.common_events_passed = 1
    assert engine.choose_storyline(state) == Storyline.DARK_SWAMP
    state.common_events_passed = 2
    assert engine.choose_storyline(state) == Storyline.ENCHANTED_FOREST
    state.common_events_passed = 3
    assert engine.choose_storyline(state) == Storyline.MOUNTAIN_FORTRESS


def test_singleton_and_question_bank():
    db1 = DatabaseConnection.get_instance(":memory:")
    db2 = DatabaseConnection.get_instance(":memory:")
    assert db1 is db2

    with pytest.raises(RuntimeError):
        DatabaseConnection(":memory:")

    bank = QuestionBank(db1)
    q1_id = bank.add_question(
        text="Which GoF pattern ensures a class has only one instance?",
        options=["Factory Method", "Singleton", "Adapter", "Observer"],
        correct_index=1,
        difficulty=Difficulty.EASY,
        topic="Design Patterns",
        explanation="Singleton restricts instantiation of a class to a single object.",
    )
    q2_id = bank.add_question(
        text="Which pattern decouples an abstraction from its implementation?",
        options=["Bridge", "Decorator", "Proxy", "Composite"],
        correct_index=0,
        difficulty=Difficulty.HARD,
        topic="Design Patterns",
        explanation="Bridge separates abstraction and implementation hierarchies.",
    )

    fetched = bank.get_question(difficulty=Difficulty.EASY, exclude=set())
    assert fetched is not None and fetched.id == q1_id
    assert fetched.is_correct(1) is True
    assert bank.get_question(difficulty=Difficulty.EASY, exclude={q1_id}) is None
    assert bank.get_by_id(q2_id).topic == "Design Patterns"