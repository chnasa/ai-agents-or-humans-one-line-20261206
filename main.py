"""AI Agents or Humans: One Line -- Who Earns More by 2027?

Writes ONE line (one sentence, at most 280 characters) to /output/entry.txt,
answering: by the end of 2027, who earns more -- AI agents or humans?

Deterministic: the same entry text is written on every run, whether /output
is empty or holds a stale file. No network, no input files, no randomness.
"""

import os

# Tournament champion v08 (Swiss 3 rounds, 3.0 pts, W3/D0/L0) — humans side,
# accountability premium; REVISED to v08r1 after panel R1 (see panel-out):
# "sued, fired or jailed" -> "go to jail" (factual fix) + payoff
# "only a human does the time". 273 chars, one sentence.
ENTRY = (
    "By the end of 2027, humans earn more than AI agents because only a human "
    "can go to jail, so clients pay $900 an hour for the one human signature "
    "that carries the blame in court when a $40 million decision goes wrong "
    "at 2am on a Sunday night, and only a human does the time."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
