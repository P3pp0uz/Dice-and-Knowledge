import pytest

from app.llm.base import LLMClient
from app.llm.logging_client import LoggingLLMClient
from app.llm.mock import MockLLMClient


class BrokenLLM(LLMClient):
    """AI finta che dà sempre errore (serve solo nei test)."""

    def generate(self, prompt: str, system: str = "") -> str:
        raise RuntimeError("Groq non risponde")


def test_logging_client_records_a_successful_call():
    client = LoggingLLMClient(MockLLMClient(reply="Ciao!"), name="narrator")

    reply = client.generate("Racconta la scena")

    assert reply == "Ciao!"
    assert len(client.records) == 1
    record = client.records[0]
    assert record["agent"] == "narrator"
    assert record["prompt"] == "Racconta la scena"
    assert record["reply"] == "Ciao!"
    assert record["error"] is None


def test_logging_client_records_errors_and_raises_them_again():
    client = LoggingLLMClient(BrokenLLM(), name="designer")

    with pytest.raises(RuntimeError):
        client.generate("Presenta la domanda")

    assert len(client.records) == 1
    assert client.records[0]["error"] == "Groq non risponde"