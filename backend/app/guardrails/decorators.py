from app.agents.base import Agent, AgentContext


class GuardrailDecorator(Agent):
    """Decorator base: avvolge un agente e controlla il testo che produce."""

    def __init__(self, agent: Agent, fallback: str = ""):
        self.agent = agent
        self.fallback = fallback

    def run(self, context: AgentContext) -> str:
        text = self.agent.run(context)
        if self.is_ok(text, context):
            return text
        return self.fallback_text(context)

    def is_ok(self, text: str, context: AgentContext) -> bool:
        return True

    def fallback_text(self, context: AgentContext) -> str:
        return self.fallback


class FormatCheckDecorator(GuardrailDecorator):
    """Controlla che il testo non sia vuoto e non sia troppo lungo."""

    MAX_CHARS = 600

    def is_ok(self, text: str, context: AgentContext) -> bool:
        return 0 < len(text.strip()) <= self.MAX_CHARS


class NoSpoilerDecorator(GuardrailDecorator):
    """Controlla che il testo non sveli la risposta giusta."""

    def is_ok(self, text: str, context: AgentContext) -> bool:
        if context.correct_answer is None:
            return True
        story_part = text
        if context.question and context.question in text:
            story_part = text.split(context.question)[0]
        return context.correct_answer.lower() not in story_part.lower()


class QuestionIntegrityDecorator(GuardrailDecorator):
    """Controlla che domanda e risposte siano presenti e identiche a quelle della banca."""

    def is_ok(self, text: str, context: AgentContext) -> bool:
        if context.question is None or not context.options:
            return True
        if context.question not in text:
            return False
        for option in context.options:
            if option not in text:
                return False
        return True

    def fallback_text(self, context: AgentContext) -> str:
        lines = [context.question]
        for letter, option in zip("ABCD", context.options):
            lines.append(f"{letter}) {option}")
        return "\n".join(lines)