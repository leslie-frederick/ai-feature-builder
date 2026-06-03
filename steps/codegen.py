from __future__ import annotations

from llm import MockLLM
from prompts import build_prompt


class CodeGenerator:
    """Produces illustrative implementation output for the designed solution."""

    def __init__(self, llm: MockLLM) -> None:
        self.llm = llm

    def run(self, requirements: str, design: str, context: str) -> str:
        prompt = build_prompt(
            "code_generator",
            requirements=requirements,
            design=design,
            context=context,
        )
        return self.llm.generate("code_generator", prompt)
