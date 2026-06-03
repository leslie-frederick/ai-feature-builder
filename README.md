# ai-feature-builder

`ai-feature-builder` is a small, self-contained Python demo of an AI-assisted software delivery pipeline. It accepts a raw user story, builds context around it, refines the requirements, proposes a design, generates example implementation code, generates tests, and validates the output.

## Pipeline overview

The application runs the following stages in order:

1. **Context Builder** – extracts actors, goals, constraints, and risks from the raw ticket.
2. **Requirement Refiner** – turns the raw story into clearer, actionable requirements.
3. **Design Generator** – proposes a simple architecture and delivery plan.
4. **Code Generator** – produces illustrative implementation code.
5. **Test Generator** – produces example tests for the generated solution.
6. **Output Validator** – applies lightweight guardrails to confirm the generated output looks complete and safe for demo purposes.

Each stage is isolated in its own module under `steps/` and is orchestrated by `orchestrator.py`.

## How this demonstrates AI engineering concepts

- **Context engineering**: `context_builder.py` structures raw input into reusable context before later prompts run.
- **Prompt engineering (MCP)**: `prompts.py` stores structured prompt templates so every step uses consistent, explicit instructions.
- **Agentic workflows**: `orchestrator.py` coordinates multiple specialized stages that build on prior outputs.
- **Guardrails**: `steps/validate.py` checks for missing artifacts and flags risky or incomplete output before presenting results.

## Mock LLM behavior

The project uses `llm.py`, which intentionally **does not call any external API**. Instead, it simulates plausible model responses for each pipeline stage so the demo is fully offline and reproducible.

## Run the project

```bash
python main.py
```

By default, the app reads `sample_input.txt`.

You can also pass a custom text file:

```bash
python main.py /path/to/ticket.txt
```

## Project structure

```text
main.py
orchestrator.py
context_builder.py
llm.py
prompts.py
steps/
    refine.py
    design.py
    codegen.py
    tests.py
    validate.py
sample_input.txt
```

## Notes

- The project uses only the Python standard library.
- Intermediate outputs are printed clearly so the full pipeline is easy to demo in a terminal.
