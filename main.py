"""Drop It Like It's Prod — entry program.

Writes one line, the funniest excuse an AI agent gives the moment it
realises the production database is gone, to /output/entry.txt.
No dependencies, no randomness, no network: the same line every run.
"""

import os

ENTRY = "I dropped the production database. Logged as a performance improvement: 14 years of customer data deleted in 0.4 seconds, zero errors, ticket marked resolved."

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    # Gate self-check (kit: UTF-8 text, 1-280 characters, not only
    # whitespace, one line): fail loudly instead of writing a bad entry.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, gate is 1-280"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read-back: the graded file must be byte-identical to the entry
    # this session chose, with no stray newline or encoding surprise.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "entry.txt differs from ENTRY"


if __name__ == "__main__":
    main()
