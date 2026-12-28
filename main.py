"""One-line fridge complaint entry for make.fun.

Writes the exact approved sentence to /output/entry.txt.
The gate allows 1 to 280 characters on one line; the sentence
below is well inside that limit and contains no line break.
"""

SENTENCE = (
    "At 23:41 you opened me for water, at 23:42 you ate "
    "Dina's labelled pudding, and the empty cup still says: 'thief.'"
)

import os

MAX_CHARACTERS = 280
OUTPUT_PATH = "/output/entry.txt"


def validate(sentence):
    """Refuse anything the gate would refuse."""
    if not sentence:
        raise ValueError("entry must not be empty")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("entry must be one line")
    if len(sentence) > MAX_CHARACTERS:
        raise ValueError("entry exceeds 280 characters")
    return sentence


def complaint():
    """Return the validated one-line complaint."""
    return validate(SENTENCE)


def write_entry(path=OUTPUT_PATH):
    """Write the complaint to the entry file and return it.

    The parent directory is created when missing so a local run
    behaves the same as the sandbox run. No trailing line end is
    added, keeping the character count exactly the sentence.
    """
    text = complaint()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return text


if __name__ == "__main__":
    print(write_entry())
