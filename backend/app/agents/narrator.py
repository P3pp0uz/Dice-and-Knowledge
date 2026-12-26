from app.agents.base import Agent, AgentContext

SYSTEM_PROMPT = (
    "Sei il narratore di un gioco da tavolo fantasy educativo chiamato Dice & Knowledge. "
    "Scrivi in italiano, al massimo 2 frasi, rivolgendoti al giocatore con il tu, "
    "con tono avventuroso. Non fare domande e non svelare risposte."
)


class Narrator(Agent):
    """Agente che racconta la scena della partita."""

    def run(self, context: AgentContext) -> str:
        prompt = (
            f"Il giocatore è un {context.character_class} "
            f"e si trova nel percorso: {context.storyline}. "
            f"Evento: {context.event}."
        )
        if context.roll is not None:
            prompt += f" Ha tirato il dado ed è uscito {context.roll}."
        prompt += " Racconta la scena."
        return self.llm.generate(prompt, system=SYSTEM_PROMPT)