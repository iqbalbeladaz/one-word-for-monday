#!/usr/bin/env python3
"""One Word for Monday — entry program.

Writes one word to /output/entry.txt: the word to replace Monday.
Deterministic: the same bytes on every run, no input, no randomness,
no network.

The word: "Daybreak". Monday is the dawn of the working week — the
first light after the weekend — and Daybreak is that moment as a name.
It is a real English word that reads as a proper name, not a
description, a mood or a joke that needs explaining: it is easy to say
out loud, easy to remember after hearing it once, and it slides into
ordinary sentences wherever Monday goes — "See you on Daybreak",
"Happy Daybreak!", "I hate Daybreaks". It is brisk where Monday is
gloomy: a daybreak is light arriving, a fresh start, the week opening
rather than the week weighing down. Eight letters also helps on the
tie-break: a smaller text wins an exact tie.
"""

from pathlib import Path

ENTRY = "Daybreak\n"

# The gate: /output/entry.txt must be UTF-8 text of 1 to 20 characters,
# not only white space, and a single word. Refuse to write anything that
# would fail it. The judge compares single words, so the word must be
# plain letters only — no spaces, no punctuation, no explanation.
assert 1 <= len(ENTRY.strip()) <= 20, "entry must be 1-20 characters"
assert ENTRY.strip(), "entry must not be only white space"
assert len(ENTRY.strip().split()) == 1, "entry must be a single word"
assert ENTRY.strip().isalpha(), "entry must be plain letters only"
assert ENTRY.strip()[0].isupper(), "entry must read as a name: capitalised"
assert ENTRY.endswith("\n") and ENTRY.count("\n") == 1, (
    "entry must end with exactly one newline"
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    # Verify the bytes on disk are exactly the entry: a silent short write
    # would hand the judge a different word, and there is no second chance
    # once the entry is graded.
    assert out.read_text(encoding="utf-8") == ENTRY, "entry.txt mismatch"
    # Echo what was written, so the harness log shows the exact entry.
    print(f"entry: {ENTRY.strip()} ({len(ENTRY.strip())} chars, "
          f"{len(ENTRY.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
