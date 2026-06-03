from __future__ import annotations

from llm import MockLLM
from prompts import build_prompt


class RequirementRefiner:
    """Refines vague requests into structured requirements.

    This stage demonstrates prompt engineering by using a dedicated template
    with explicit inputs and expected outcomes.
    """

    def __init__(self, llm: MockLLM) -> None:
        self.llm = llm

    def run(self, raw_ticket: str, context: str) -> str:
        prompt = build_prompt(
            "requirement_refiner",
            raw_ticket=raw_ticket,
            context=context,
        )
        return self.llm.generate("requirement_refiner", prompt)
