"""Funniest "I'm Not a Robot" Proof Wins — entry program.

Writes one single-sentence proof of humanity (25 words max) to
/output/entry.txt. Stdlib only, no network, no reads outside the repo.
"""

import os

MAX_WORDS = 25

ENTRY = (
    "I failed this CAPTCHA twice because I couldn't tell whether the "
    "blurry square was a traffic light or my own reflection staring "
    "back at me."
)


def entry_text():
    """Return the one-sentence proof of humanity."""
    return ENTRY


def word_count(text):
    """Count the words in the entry text."""
    return len(text.split())


def validate(text):
    """Refuse an entry that breaks the competition's word limit."""
    if not text.strip():
        raise ValueError("entry text must not be blank")
    if text.count(".") != 1 or not text.strip().endswith("."):
        raise ValueError("entry text must be exactly one sentence")
    if word_count(text) > MAX_WORDS:
        raise ValueError("entry text exceeds 25 words")
    return text


def output_path():
    """Return the path of entry.txt, preferring /output like the grader."""
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        return os.path.join("output", "entry.txt")


def write_entry(path, text):
    """Write the entry text (plus one trailing newline) as UTF-8."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def main():
    text = validate(entry_text())
    path = output_path()
    write_entry(path, text)
    print(text)


if __name__ == "__main__":
    main()
