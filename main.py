"""One sentence to grow AgentQuest.

Writes a single sentence holding one idea for more badge mints and more
daily check-ins to <output_dir>/entry.txt. Standard library only, no
network, no randomness, fully deterministic.
"""

import os
from pathlib import Path

SENTENCE = (
    "Give players a Streak Shield badge after seven straight daily "
    "check-ins that they can gift to one friend, so the gift draws a new "
    "person into the daily check-in loop while the shield saves its "
    "owner's streak after one missed day."
)


def main() -> None:
    # The sealed gate accepts 1-240 characters of non-whitespace text.
    stripped = SENTENCE.strip()
    if not stripped or len(stripped) > 240 or stripped.count(".") != 1:
        raise ValueError("sentence must be one sentence of 1-240 characters")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
