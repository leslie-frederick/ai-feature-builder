from __future__ import annotations

from context_builder import ContextBuilder
from llm import MockLLM
from steps.codegen import CodeGenerator
from steps.design import DesignGenerator
from steps.refine import RequirementRefiner
from steps.tests import TestGenerator
from steps.validate import OutputValidator


class AIFeatureBuilderOrchestrator:
    """Coordinates the end-to-end AI-assisted delivery workflow."""

    def __init__(self) -> None:
        self.llm = MockLLM()
        self.context_builder = ContextBuilder(self.llm)
        self.requirement_refiner = RequirementRefiner(self.llm)
        self.design_generator = DesignGenerator(self.llm)
        self.code_generator = CodeGenerator(self.llm)
        self.test_generator = TestGenerator(self.llm)
        self.output_validator = OutputValidator(self.llm)

    def run(self, raw_ticket: str) -> dict[str, str]:
        self._print_stage("Raw Input", raw_ticket)

        context = self.context_builder.build(raw_ticket)
        self._print_stage("1. Context Builder", context)

        refined_requirements = self.requirement_refiner.run(raw_ticket, context)
        self._print_stage("2. Requirement Refiner", refined_requirements)

        design = self.design_generator.run(refined_requirements, context)
        self._print_stage("3. Design Generator", design)

        code = self.code_generator.run(refined_requirements, design, context)
        self._print_stage("4. Code Generator", code)

        tests = self.test_generator.run(refined_requirements, design, code)
        self._print_stage("5. Test Generator", tests)

        validation = self.output_validator.run(
            refined_requirements=refined_requirements,
            design=design,
            code=code,
            tests=tests,
        )
        self._print_stage("6. Output Validator", validation)

        return {
            "context": context,
            "requirements": refined_requirements,
            "design": design,
            "code": code,
            "tests": tests,
            "validation": validation,
        }

    @staticmethod
    def _print_stage(title: str, content: str) -> None:
        print(f"\n{'=' * 72}\n{title}\n{'=' * 72}")
        print(content)
