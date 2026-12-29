import logging
import time
from datetime import datetime, timezone

from app.llm.base import LLMClient

logger = logging.getLogger("dice_and_knowledge.ai_calls")


class LoggingLLMClient(LLMClient):
    """Decorator: avvolge un LLMClient e registra ogni chiamata all'AI."""

    def __init__(self, inner: LLMClient, name: str = "llm"):
        self.inner = inner
        self.name = name
        self.records: list[dict] = []

    def generate(self, prompt: str, system: str = "") -> str:
        start = time.perf_counter()
        reply = ""
        error = None
        try:
            reply = self.inner.generate(prompt, system)
            return reply
        except Exception as exc:
            error = str(exc)
            raise
        finally:
            record = {
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "agent": self.name,
                "prompt": prompt,
                "reply": reply,
                "seconds": round(time.perf_counter() - start, 3),
                "error": error,
            }
            self.records.append(record)
            logger.info("[AI %s] %.3fs error=%s", self.name, record["seconds"], error)