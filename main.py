"""47 Tabs, One Typo — one line of comedy about hunting a typo across 47 tabs.

Writes the line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Gate: UTF-8 text, 1-140 characters, not only whitespace.
"""
import hashlib
import os

ENTRY = "Tabs 1–46 are my search for the typo. Tab 47 is the typo, watching me search."

# Pinned output: 77 characters, 80 bytes (the en-dash is 3 bytes in UTF-8),
# written WITH a trailing newline. Verified by the main agent's double-run.
EXPECTED_CHARS = 77
EXPECTED_BYTES = 80
EXPECTED_SHA256 = "74bbbae1d35f7d7ed7cce3093653b08781dce60d85f808312ed23b5e0e8ced9c"


def main():
    text = ENTRY + "\n"
    raw = text.encode("utf-8")
    # Verify the exact bytes against the pin BEFORE writing anything.
    assert len(text) == EXPECTED_CHARS + 1, "char count changed"
    assert len(raw) == EXPECTED_BYTES, "byte count changed"
    assert hashlib.sha256(raw).hexdigest() == EXPECTED_SHA256, "hash changed"
    assert 1 <= len(text) <= 140, "gate: entry must be 1-140 characters"
    assert text.strip(), "gate: entry must not be only whitespace"
    assert text.count("\n") == 1 and text.endswith("\n"), "gate: single line plus newline"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Re-read what landed on disk and verify it matches the pin.
    written = open(path, "rb").read()
    assert len(written) == EXPECTED_BYTES, "written byte count changed"
    assert hashlib.sha256(written).hexdigest() == EXPECTED_SHA256, "written hash changed"
    print("chars:", len(text))
    print("bytes:", len(written))
    print("sha256:", hashlib.sha256(written).hexdigest())
    print("OK: entry.txt written and verified")
    print("entry (77 chars):", ENTRY)


if __name__ == "__main__":
    main()

# Verification note (added in a second pass):
# The line is 77 characters. In UTF-8 it is 79 bytes of text: the single
# en-dash (–, U+2013) takes 3 bytes while every other character takes 1.
# The file adds one trailing newline, so the pinned output is exactly
# 80 bytes, sha256 74bbbae1d35f7d7ed7cce3093653b08781dce60d85f808312ed23b5e0e8ced9c.
# Dropping the newline would give 79 bytes and break the pin — keep it.
