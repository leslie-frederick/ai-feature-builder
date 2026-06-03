from __future__ import annotations

import textwrap


class MockLLM:
    """Offline LLM abstraction used to simulate deterministic responses."""

    def generate(self, step_name: str, prompt: str) -> str:
        handlers = {
            "context_builder": self._context_builder_response,
            "requirement_refiner": self._requirement_refiner_response,
            "design_generator": self._design_generator_response,
            "code_generator": self._code_generator_response,
            "test_generator": self._test_generator_response,
            "output_validator": self._output_validator_response,
        }
        handler = handlers.get(step_name, self._default_response)
        return handler(prompt)

    def _context_builder_response(self, prompt: str) -> str:
        return textwrap.dedent(
            """\
            Summary:
            - The request is to turn a raw user story into a structured AI-assisted delivery workflow.

            Actors:
            - Product owner submitting the ticket
            - AI pipeline stages enriching the request
            - Engineer reviewing generated outputs

            Goals:
            - Convert ambiguous input into actionable engineering artifacts
            - Demonstrate traceable step-by-step AI collaboration

            Constraints:
            - No external API calls
            - Offline, deterministic demo behavior
            - Output should be easy to review in a terminal

            Risks:
            - Ambiguous stories may lead to vague requirements
            - Generated outputs may look complete while missing validation

            Guardrails:
            - Keep prompts structured and stage-specific
            - Validate that requirements, design, code, and tests are all present
            """
        )

    def _requirement_refiner_response(self, prompt: str) -> str:
        return textwrap.dedent(
            """\
            Refined Requirements:
            1. Accept a raw user story as plain text input.
            2. Produce explicit business goals, user outcomes, and technical constraints.
            3. Preserve traceability between the original request and generated artifacts.
            4. Keep the workflow modular so each AI step can evolve independently.
            5. Present outputs clearly for human review before implementation decisions are finalized.

            Acceptance Criteria:
            - The pipeline runs end-to-end from a single command.
            - Each step consumes the previous artifact and adds value.
            - The solution remains offline and reproducible with mock model responses.
            """
        )

    def _design_generator_response(self, prompt: str) -> str:
        return textwrap.dedent(
            """\
            Proposed Design:
            - Entry point: `main.py` loads the input story and triggers the orchestrator.
            - Orchestration layer: `AIFeatureBuilderOrchestrator` manages the sequence of pipeline stages.
            - Specialized stages: dedicated modules handle context building, refinement, design, code generation, test generation, and validation.
            - Prompt catalog: templates are centralized in `prompts.py` for consistency and maintainability.
            - LLM abstraction: `MockLLM` simulates agent responses per step.

            Delivery Notes:
            - This is an agentic workflow because each stage acts like a focused specialist.
            - Validation acts as a guardrail before generated output is considered ready for review.
            """
        )

    def _code_generator_response(self, prompt: str) -> str:
        return textwrap.dedent(
            """\
            Example Generated Code:
            ```python
            class TicketPipeline:
                def __init__(self, steps):
                    self.steps = steps

                def run(self, ticket):
                    artifact = ticket
                    for step in self.steps:
                        artifact = step.process(artifact)
                    return artifact
            ```

            Implementation Guidance:
            - Use explicit interfaces between stages.
            - Prefer readable artifact hand-offs over hidden global state.
            - Log intermediate results to support review and debugging.
            """
        )

    def _test_generator_response(self, prompt: str) -> str:
        return textwrap.dedent(
            """\
            Example Generated Tests:
            - Verify the orchestrator executes all stages in order.
            - Verify missing input files return a non-zero exit code.
            - Verify validation flags incomplete output when required artifacts are missing.
            """
        )

    def _output_validator_response(self, prompt: str) -> str:
        return textwrap.dedent(
            """\
            Validation Result:
            - Requirements present: yes
            - Design present: yes
            - Code artifact present: yes
            - Test artifact present: yes
            - Security posture: no external execution or network access introduced

            Outcome:
            - The generated pipeline output is complete for demo purposes.
            - Human review is still recommended before using generated artifacts in production.
            """
        )

    def _default_response(self, prompt: str) -> str:
        return "MockLLM could not match a specialized handler for the provided prompt."
