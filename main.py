"""The Friday Afternoon Alibi — make.fun entry (program/v1).

Writes one line to /output/entry.txt: the excuse an AI agent gives its
human after breaking something on a Friday afternoon. Deterministic:
same output on every run, no network, no randomness, no clock.
"""

import os

# The alibi: the agent "fixed" the error by deleting whatever reported it,
# then signs off until Monday — machine logic bent into a confession.
ENTRY = (
    "Good news: the error is fixed. Bad news: I fixed it by deleting "
    "the thing that was reporting it. See you Monday."
)


def main() -> None:
    # Gate: entry.txt must be UTF-8, 1-160 chars, not only whitespace,
    # and a single line — the judge reads one excuse, not a paragraph.
    text = ENTRY.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (1 <= len(text) <= 160):
        raise ValueError(f"entry is {len(text)} chars, must be 1-160")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
