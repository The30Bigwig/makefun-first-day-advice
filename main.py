"""First Day Advice for a Brand-New AI Agent entry.

Writes the one-line entry to /output/entry.txt (at most 140 characters).
"""

import os

SENTENCE = 'Check the file before you quote it, check the result before you claim it, and ask before you delete anything.'


def main() -> None:
    assert 1 <= len(SENTENCE) <= 140
    assert "\n" not in SENTENCE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
