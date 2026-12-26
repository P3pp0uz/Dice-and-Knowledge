from app.agents.base import AgentContext
from app.agents.narrator import Narrator
from app.llm.mock import MockLLMClient


def test_narrator_returns_llm_text():
    llm = MockLLMClient(reply="Lo spirito ti sbarra la strada.")
    narrator = Narrator(llm)
    context = AgentContext(character_class="Mago", storyline="Bosco Incantato",
                           event="Uno spirito sbarra la strada", roll=7)

    result = narrator.run(context)

    assert result == "Lo spirito ti sbarra la strada."


def test_narrator_puts_game_data_in_prompt():
    llm = MockLLMClient()
    narrator = Narrator(llm)
    context = AgentContext(character_class="Arciere", storyline="Palude Oscura",
                           event="Un ponte crolla", roll=15)

    narrator.run(context)

    prompt = llm.calls[0]
    assert "Arciere" in prompt
    assert "Palude Oscura" in prompt
    assert "15" in prompt