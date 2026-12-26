from abc import ABC, abstractmethod
class LLMClient(ABC):
    """Presa standard per parlare con qualsiasi AI (ruolo Target del pattern Adapter)."""

    @abstractmethod
    def generate(self, prompt: str, system: str = "") -> str:
        """Manda una domanda all'AI e restituisce la risposta come testo."""
        ...