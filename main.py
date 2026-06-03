from __future__ import annotations

import sys
from pathlib import Path

from orchestrator import AIFeatureBuilderOrchestrator


DEFAULT_INPUT = Path(__file__).with_name("sample_input.txt")


def load_user_story(path: Path) -> str:
    return path.read_text(encoding="utf-8").strip()


def main() -> int:
    input_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_INPUT

    if not input_path.exists():
        print(f"Input file not found: {input_path}")
        return 1

    user_story = load_user_story(input_path)
    orchestrator = AIFeatureBuilderOrchestrator()
    orchestrator.run(user_story)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
