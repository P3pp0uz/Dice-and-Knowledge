import pytest

from app.agents.base import Agent, AgentContext
from app.agents.designer import ChallengeDesigner
from app.agents.evaluator import Evaluator
from app.guardrails.decorators import (
    FormatCheckDecorator,
    NoSpoilerDecorator,
    QuestionIntegrityDecorator,
)
from app.llm.mock import MockLLMClient

QUESTION = "Qual è il pianeta più vicino al Sole?"
OPTIONS = ["Venere", "Mercurio", "Marte", "Terra"]


def make_context(**extra):
    return AgentContext(character_class="Mago", storyline="Bosco Incantato",
                        event="Uno spirito ti sfida", question=QUESTION,
                        options=OPTIONS, correct_answer="Mercurio", **extra)


class FixedAgent(Agent):
    """Agente finto che restituisce sempre lo stesso testo (serve solo nei test)."""

    def __init__(self, text: str):
        self.text = text

    def run(self, context: AgentContext) -> str:
        return self.text


# ---------- Designer ----------

def test_designer_keeps_question_and_options():
    designer = ChallengeDesigner(MockLLMClient(reply="Lo spirito ti mette alla prova."))
    text = designer.run(make_context())
    assert text.startswith("Lo spirito ti mette alla prova.")
    assert QUESTION in text
    assert "B) Mercurio" in text


def test_designer_needs_a_question():
    designer = ChallengeDesigner(MockLLMClient())
    context = AgentContext(character_class="Mago", storyline="Bosco", event="Niente")
    with pytest.raises(ValueError):
        designer.run(context)


# ---------- Valutatore ----------

def test_evaluator_says_correct_ignoring_case():
    llm = MockLLMClient()
    Evaluator(llm).run(make_context(player_answer=" mercurio "))
    assert "GIUSTA" in llm.calls[0]


def test_evaluator_says_wrong():
    llm = MockLLMClient()
    Evaluator(llm).run(make_context(player_answer="Marte"))
    assert "SBAGLIATA" in llm.calls[0]


# ---------- Guardrail ----------

def test_format_check_replaces_empty_text():
    guarded = FormatCheckDecorator(FixedAgent("   "), fallback="Il viaggio continua...")
    assert guarded.run(make_context()) == "Il viaggio continua..."


def test_format_check_lets_normal_text_pass():
    guarded = FormatCheckDecorator(FixedAgent("Una scena normale."), fallback="X")
    assert guarded.run(make_context()) == "Una scena normale."


def test_no_spoiler_blocks_the_answer_in_the_story():
    guarded = NoSpoilerDecorator(FixedAgent("Pensa al piccolo Mercurio..."), fallback="Scena sicura.")
    assert guarded.run(make_context()) == "Scena sicura."


def test_no_spoiler_ignores_the_answer_inside_the_options():
    designer = ChallengeDesigner(MockLLMClient(reply="Lo spirito ti sfida."))
    guarded = NoSpoilerDecorator(designer, fallback="X")
    assert guarded.run(make_context()) != "X"


def test_question_integrity_restores_original_question():
    changed = FixedAgent("Lo spirito ti sfida.\n\nQual è il pianeta più caldo?\nA) Venere")
    guarded = QuestionIntegrityDecorator(changed)
    text = guarded.run(make_context())
    assert text.startswith(QUESTION)
    assert "D) Terra" in text