from __future__ import annotations

from llm import MockLLM
from prompts import build_prompt


class ContextBuilder:
    """Builds structured delivery context from a raw ticket.

    This is the context engineering layer: it turns an unstructured request
    into a reusable artifact that later stages can reference consistently.
    """

    def __init__(self, llm: MockLLM) -> None:
        self.llm = llm

    def build(self, raw_ticket: str) -> str:
        prompt = build_prompt(
            "context_builder",
            raw_ticket=raw_ticket,
        )
        return self.llm.generate("context_builder", prompt)
