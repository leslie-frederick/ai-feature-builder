from __future__ import annotations

from llm import MockLLM
from prompts import build_prompt


class DesignGenerator:
    """Generates a simple technical design from refined requirements."""

    def __init__(self, llm: MockLLM) -> None:
        self.llm = llm

    def run(self, requirements: str, context: str) -> str:
        prompt = build_prompt(
            "design_generator",
            requirements=requirements,
            context=context,
        )
        return self.llm.generate("design_generator", prompt)
