from __future__ import annotations

from llm import MockLLM
from prompts import build_prompt


class OutputValidator:
    """Applies lightweight guardrails to generated artifacts.

    This stage represents the guardrail layer of the demo. It ensures the
    pipeline produced the expected categories of output before a human consumes
    the generated artifacts.
    """

    def __init__(self, llm: MockLLM) -> None:
        self.llm = llm

    def run(self, *, refined_requirements: str, design: str, code: str, tests: str) -> str:
        prompt = build_prompt(
            "output_validator",
            requirements=refined_requirements,
            design=design,
            code=code,
            tests=tests,
        )

        required_artifacts = {
            "requirements": refined_requirements.strip(),
            "design": design.strip(),
            "code": code.strip(),
            "tests": tests.strip(),
        }
        missing = [name for name, value in required_artifacts.items() if not value]
        if missing:
            return f"Validation Result:\n- Missing artifacts: {', '.join(missing)}"

        return self.llm.generate("output_validator", prompt)
