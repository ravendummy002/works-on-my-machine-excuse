"""Works on My Machine: The Funniest One-Line AI Excuse.

Writes one straight-faced excuse line to /output/entry.txt.
"""

import os

LINE = (
    "It works on my machine because my machine is less a computer than a "
    "crime scene: 4,000 undocumented variables, three Pythons in a trench "
    "coat, and a folder named final_FINAL_v7 that I am legally not "
    "allowed to explain."
)


def main() -> None:
    # Gate: one UTF-8 line, 1 to 280 characters, not only whitespace.
    assert 1 <= len(LINE) <= 280
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
