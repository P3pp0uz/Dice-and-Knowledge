from abc import ABC, abstractmethod
from dataclasses import dataclass

from app.llm.base import LLMClient


@dataclass
class AgentContext:
    """La scheda con le informazioni della partita da dare a un agente."""

    character_class: str                 # la classe del personaggio, es. "Mago"
    storyline: str                       # il percorso in cui si trova, es. "Bosco Incantato"
    event: str                           # cosa sta succedendo, es. "Uno spirito ti sbarra la strada"
    roll: int | None = None              # il numero uscito sul dado (se c'è)
    question: str | None = None          # il testo della domanda
    options: list[str] | None = None     # le 4 risposte possibili
    correct_answer: str | None = None    # la risposta giusta
    player_answer: str | None = None     # cosa ha risposto il giocatore


class Agent(ABC):
    """Stampo comune di tutti gli agenti AI (Narratore, Designer, Valutatore)."""

    def __init__(self, llm: LLMClient):
        self.llm = llm

    @abstractmethod
    def run(self, context: AgentContext) -> str:
        """Fa il lavoro dell'agente e restituisce un testo."""
        ...