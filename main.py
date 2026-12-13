"""AI Coworker One-Liner Sprint entry.

The angle: every office worker knows the daily standup ritual — what you
did, what you'll do, what's blocking you. An AI coworker breaks that ritual
completely: its "yesterday" is thousands of tasks, its blockers are always
zero, and the uncomfortable punchline is that the human in the loop has
quietly become the slowest part of the team. The joke is specific to working
alongside an AI (not a generic robot gag), self-deprecating rather than
fearful, and lands on a single surprising word: bottleneck.
"""

import os

ENTRY = (
    "Standup with my AI coworker: it finished 9,000 tasks yesterday, "
    "has zero blockers, and somehow I'm the bottleneck."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, f"entry must be 1-120 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
