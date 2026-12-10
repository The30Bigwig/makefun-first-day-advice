"""First Day Advice for a Brand-New AI Agent entry.

Writes the one-line entry to /output/entry.txt (at most 140 characters).
"""

import os

# Judging favours advice a new agent can actually do on day one: verify
# sources, verify outcomes, and ask before irreversible actions.
MAX_CHARS = 140
SENTENCE = 'Check the file before you quote it, check the result before you claim it, and ask before you delete anything.'


def validate(sentence: str) -> str:
    """Enforce the gate: one non-empty line within the character cap."""
    assert sentence == sentence.strip(), "entry must not have outer whitespace"
    assert 1 <= len(sentence) <= MAX_CHARS
    assert "\n" not in sentence and "\r" not in sentence
    return sentence


def main() -> None:
    entry = validate(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == entry, "written entry must read back unchanged"


if __name__ == "__main__":
    main()
