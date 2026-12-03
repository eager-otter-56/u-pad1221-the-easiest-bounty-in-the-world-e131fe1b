#!/usr/bin/env python3
"""The Easiest Bounty in the World — single-word entry.

Writes exactly one word to entry.txt in MAKEFUN_OUTPUT_DIR.
The word carries a whole scene in a single breath: the taste that
lingers after the thing itself is gone — a sensory landing with no
setup and no explanation needed.
"""

import os

WORD = "Aftertaste"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Gate assertions: exactly one word, 1-280 UTF-8 characters.
    assert isinstance(WORD, str) and WORD.strip() == WORD and WORD
    assert len(WORD) <= 280
    assert len(WORD.split()) == 1, "entry must be exactly one word"
    assert all(c.isalpha() for c in WORD), "entry must be a single word"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)
    os.chmod(path, 0o644)
    # Readback check: what was written is exactly the word.
    with open(path, encoding="utf-8") as f:
        assert f.read() == WORD


if __name__ == "__main__":
    main()
