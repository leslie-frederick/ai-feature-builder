from __future__ import annotations

from llm import MockLLM
from prompts import build_prompt


class TestGenerator:
    """Produces test ideas for the generated solution."""

    def __init__(self, llm: MockLLM) -> None:
        self.llm = llm

    def run(self, requirements: str, design: str, code: str) -> str:
        prompt = build_prompt(
            "test_generator",
            requirements=requirements,
            design=design,
            code=code,
        )
        return self.llm.generate("test_generator", prompt)
