from __future__ import annotations

PROMPTS = {
    "context_builder": """\
    System role: context engineering specialist.
    Task: analyze the raw ticket and extract reusable delivery context.
    Raw ticket:
    {raw_ticket}
    """,
    "requirement_refiner": """\
    System role: requirement refinement specialist.
    Task: turn the raw request into clear requirements and acceptance criteria.
    Raw ticket:
    {raw_ticket}

    Existing context:
    {context}
    """,
    "design_generator": """\
    System role: solution design specialist.
    Task: propose a modular implementation plan based on the refined requirements.
    Refined requirements:
    {requirements}

    Existing context:
    {context}
    """,
    "code_generator": """\
    System role: implementation planning specialist.
    Task: provide example implementation guidance and illustrative code.
    Refined requirements:
    {requirements}

    Design:
    {design}

    Context:
    {context}
    """,
    "test_generator": """\
    System role: quality engineering specialist.
    Task: propose tests for the generated implementation.
    Refined requirements:
    {requirements}

    Design:
    {design}

    Code:
    {code}
    """,
    "output_validator": """\
    System role: validation and guardrails specialist.
    Task: verify the output looks complete and safe for demo review.
    Requirements:
    {requirements}

    Design:
    {design}

    Code:
    {code}

    Tests:
    {tests}
    """,
}


def build_prompt(template_name: str, **values: str) -> str:
    template = PROMPTS[template_name]
    return template.format(**values).strip()
