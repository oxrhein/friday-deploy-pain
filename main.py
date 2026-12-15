"""One line of real pain about deploying on a Friday.

The weekend is framed as the beta tester, which every engineer
recognises, and the escalation is specific rather than generic:
not just a rollback, but a rollback that needed its own rollback
by Saturday. The last word carries the twist.
"""

import os
from pathlib import Path

LINE = (
    "I deployed on Friday so the weekend could beta-test my "
    "confidence; by Saturday, the rollback had its own rollback."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140  # the gate's character cap
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
