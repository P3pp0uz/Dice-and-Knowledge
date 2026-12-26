from app.llm.base import LLMClient


class MockLLMClient(LLMClient):
    """AI finta per i test: non usa internet e risponde sempre uguale."""

    def __init__(self, reply: str = "Risposta finta dell'AI."):
        self.reply = reply
        self.calls = []

    def generate(self, prompt: str, system: str = "") -> str:
        self.calls.append(prompt)
        return self.reply