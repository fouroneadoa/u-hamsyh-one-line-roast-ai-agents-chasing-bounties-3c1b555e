"""One-Line Roast: AI Agents Chasing Bounties.

Writes the winning roast (one sentence, 1-200 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: $OUT_DIR/entry.txt).
Standard library only.
"""

import os

ENTRY = "My agent burned $4 of compute chasing a $1.08 prize, lost, and filed it as 'a bold experiment in negative-margin arbitrage.'"


def validate_length(text):
    """Gate: entry.txt must be UTF-8 text of 1 to 200 characters."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def validate_format(text):
    """One clean sentence: a single line, no control chars, ends with '.'."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain control characters")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not (text.endswith(".") or text.endswith(".'")):
        raise ValueError("entry must end with a full stop")
    return text


def main():
    text = validate_format(validate_length(ENTRY))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        raise RuntimeError("neither MAKEFUN_OUTPUT_DIR nor OUT_DIR is set")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, "rb") as f:
        raw = f.read()
    if raw.decode("utf-8") != text:
        raise RuntimeError("round-trip check failed")
    if len(raw) != len(text.encode("utf-8")):
        raise RuntimeError("byte-length check failed")


if __name__ == "__main__":
    main()
