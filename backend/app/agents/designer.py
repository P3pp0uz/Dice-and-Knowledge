from app.agents.base import Agent, AgentContext

SYSTEM_PROMPT = (
    "Sei il game master di un gioco da tavolo fantasy educativo chiamato Dice & Knowledge. "
    "Ti viene data una domanda a scelta multipla. Scrivi UNA sola frase in italiano che "
    "introduce la sfida dentro la storia, rivolgendoti al giocatore con il tu. "
    "Non riscrivere la domanda, non elencare le risposte e non suggerire quella giusta."
)


class ChallengeDesigner(Agent):
    """Agente che presenta la domanda della banca dentro la storia."""

    def run(self, context: AgentContext) -> str:
        if context.question is None or not context.options:
            raise ValueError("Il Designer ha bisogno di una domanda e delle risposte.")

        prompt = (
            f"Il giocatore è un {context.character_class} nel percorso: {context.storyline}. "
            f"Evento: {context.event}. "
            f"Domanda della sfida: {context.question}"
        )
        intro = self.llm.generate(prompt, system=SYSTEM_PROMPT).strip()

        lines = [intro, "", context.question]
        for letter, option in zip("ABCD", context.options):
            lines.append(f"{letter}) {option}")
        return "\n".join(lines)