"""Entry for the make.fun contest: One Line: The Funniest Excuse for Being Late."""

import os

SENTENCE = "Sorry I'm late — my cat sat on my keys, looked me in the eye, and promoted herself to manager of my morning."
MAX_CHARS = 199


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line without tabs")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry exceeds {MAX_CHARS} characters")
    if "cat" not in text:
        raise ValueError("entry must mention the cat who caused the delay")
    return text


def main():
    entry = validate(SENTENCE)
    out_path = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
