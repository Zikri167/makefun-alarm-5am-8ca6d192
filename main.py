"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one cheerful, slightly smug alarm-clock text to /output/entry.txt.
"""

import os

ENTRY = "5 a.m. alert: I've scheduled your regret for 5:07 if you stay in bed, with a follow-up at lunch."


def main():
    # Keep the text-off contract honest: one short line, final period.
    assert 1 <= len(ENTRY) <= 140 and ENTRY.endswith(".") and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
