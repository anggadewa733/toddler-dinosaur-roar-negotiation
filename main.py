#!/usr/bin/env python3
"""Toddler's One-Line Negotiation — make.fun text entry.

Brief: a single funny line, at most 120 characters, that a toddler says
while negotiating with a parent over bedtime, vegetables, or one more
story. Judged pairwise on toddler voice, one-read joke, freshness, and
staying truly one line.

Mechanism: hostage exchange applied with toddler consistency — two
stories, or the sleeping baby gets the dinosaur roar. Ends on the
noun-image "roar!"; 67 chars, inside the 50-65% of cap band.
"""

import os
from pathlib import Path

ENTRY = "Mama, no bedtime: two stories or I wake baby with my dinosaur roar!"

MAX_CHARS = 120


def check(entry: str) -> None:
    assert entry == entry.strip(), "no leading/trailing whitespace"
    assert "\n" not in entry and "\r" not in entry, "must stay truly one line"
    assert len(entry) <= MAX_CHARS, f"over {MAX_CHARS} chars: {len(entry)}"
    assert 60 <= len(entry) <= 78, f"outside 50-65% band: {len(entry)} chars"
    # Brief elements: parent addressed, negotiation topic present.
    assert "Mama" in entry, "parent must be addressed"
    assert "bedtime" in entry, "bedtime negotiation missing"
    assert "stories" in entry, "one-more-story negotiation missing"
    # Persona vocab: at least two of bedtime / vegetables / story terms.
    vocab = [w for w in ("bedtime", "vegetables", "peas", "stories") if w in entry]
    assert len(vocab) >= 2, f"need >=2 persona-vocab terms, got {vocab}"
    # Negotiation structure: demand, then the "or" consequence.
    assert "two stories or I wake" in entry, "demand-or-consequence structure missing"
    # Second twist: concrete consequence, not an abstract threat.
    assert "wake baby" in entry, "concrete consequence missing"
    # Ending is a noun-image, never abstract/time.
    assert entry.endswith("roar!"), "must end on the dinosaur roar"


def main() -> None:
    check(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote entry.txt ({len(ENTRY)} chars): {ENTRY}")


if __name__ == "__main__":
    main()
