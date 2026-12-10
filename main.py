"""Write one funny error message for real life to /output/entry.txt.

One sentence, at most 25 words, with a realistic error code: the
alarm clock that lost a legal battle with the snooze button.
Deterministic: the same text, byte for byte, on every run. No network,
no randomness, no trailing whitespace.

The joke: 0x00000005 is the real Windows ERROR_ACCESS_DENIED code, so
the deadpan "Access denied" is genuine, and the punchline is the snooze
button lawyering up against the alarm.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"
MAX_CHARS = 180
MAX_WORDS = 25

ERROR_CODE = "ERROR 0x00000005"
MESSAGE_PARTS = [
    "Access denied - your alarm tried to wake you up,",
    "but your snooze button filed a restraining order.",
]

LINE = ERROR_CODE + ": " + " ".join(MESSAGE_PARTS) + "\n"


def validate_line(text):
    """The gate needs UTF-8 text of 1 to 180 characters, not only whitespace."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("line must be 1 to %d characters, got %d" % (MAX_CHARS, len(text)))
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    text.encode("utf-8")
    if "\n" in text.rstrip("\n"):
        raise ValueError("line must be a single line")
    if text.rstrip("\n") != text.rstrip():
        raise ValueError("line must not have trailing whitespace")
    if len(text.rstrip("\n").split()) > MAX_WORDS:
        raise ValueError("line must be at most %d words" % MAX_WORDS)


def output_path():
    return os.path.join(OUTPUT_DIR, OUTPUT_FILE)


def write_entry(text):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # The grader reads /output as another user: the file must be world-readable.
    os.chmod(path, 0o644)


def main():
    validate_line(LINE)
    write_entry(LINE)


if __name__ == "__main__":
    main()
