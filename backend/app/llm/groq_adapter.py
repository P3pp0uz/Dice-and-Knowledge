import os

from groq import Groq

from app.llm.base import LLMClient


class GroqAdapter(LLMClient):
    """Adapter: fa usare l'AI di Groq attraverso la presa standard LLMClient."""

    def __init__(self, api_key: str | None = None, model: str | None = None):
        self.client = Groq(api_key=api_key or os.environ["GROQ_API_KEY"])
        self.model = model or os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")

    def generate(self, prompt: str, system: str = "") -> str:
        messages = []
        if system:
            messages.append({"role": "system", "content": system})
        messages.append({"role": "user", "content": prompt})

        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
        )
        return response.choices[0].message.content