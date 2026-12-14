"""Snoozed Nine Times — the alarm clock's one-line excuse.

Writes the excuse to /output/entry.txt (the bounty harness reads it there)
and echoes it to stdout. No dependencies, no network.
"""

import os

LINE = (
    "I did ring at 7 — you snoozed me nine times, threw me at the wall, "
    "and somehow I'm the one with commitment issues?"
)


def main() -> None:
    # One line, by construction: no embedded newline can sneak into the entry.
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
