from app.agents.base import Agent, AgentContext

SYSTEM_PROMPT = (
    "Sei il valutatore di un gioco da tavolo fantasy educativo chiamato Dice & Knowledge. "
    "Ti viene detto se il giocatore ha risposto bene o male a una domanda. "
    "Scrivi in italiano, al massimo 2 frasi, rivolgendoti al giocatore con il tu: "
    "conferma il risultato e spiega brevemente perché la risposta giusta è quella giusta. "
    "Sii incoraggiante anche quando sbaglia."
)


class Evaluator(Agent):
    """Agente che commenta la risposta del giocatore per farlo imparare."""

    def run(self, context: AgentContext) -> str:
        if context.question is None or context.correct_answer is None or context.player_answer is None:
            raise ValueError("Il Valutatore ha bisogno di domanda, risposta giusta e risposta del giocatore.")

        is_correct = context.player_answer.strip().lower() == context.correct_answer.strip().lower()
        result = "GIUSTA" if is_correct else "SBAGLIATA"

        prompt = (
            f"Domanda: {context.question} "
            f"Risposta giusta: {context.correct_answer}. "
            f"Il giocatore ha risposto: {context.player_answer}. "
            f"La risposta del giocatore è {result}."
        )
        return self.llm.generate(prompt, system=SYSTEM_PROMPT)