"""Entry for 'The Funniest One-Line Excuse Your Printer Gave for Jamming Again'.

The printer read the birthday card, stopped at the exact phrase that
would expose a four-year family secret, and refused to be the one who
tells her. Writes that one excuse line, in the printer's own
first-person voice, to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to
/output/entry.txt, per the bounty rules). Standard library only.
"""

import os
import sys

ENTRY = (
    "I jammed at 'happy 60th' on your mom's birthday card because "
    "she's been 59 since 2022, and I'm not telling her."
)

MAX_CHARS = 160


def validate(text):
    # The bounty gate: one printable line of 1..160 characters, exactly
    # as judged. Reject anything that would change the line on paper:
    # surrounding whitespace, line breaks, or control characters.
    if text != text.strip() or not text:
        raise ValueError("entry must not be empty or padded")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)
    return text


def main():
    line = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # Write the judged line verbatim plus one trailing newline, and
    # flush it to disk before reporting success.
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
        f.flush()
        os.fsync(f.fileno())
    return 0


if __name__ == "__main__":
    sys.exit(main())
