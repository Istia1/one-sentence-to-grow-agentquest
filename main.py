"""Write one sentence: a growth idea for AgentQuest."""

import os
from pathlib import Path

SENTENCE = (
    "Bank one streak shield after six straight daily check-ins that "
    "forgives a single missed day, so one slip never wipes the streak "
    "that earns the next badge; the owner keeps checking in to mint it."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    target = Path(output_dir) if output_dir else Path("/output")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
