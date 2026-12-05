"""The Excuse You Blurt Out After Wiping Production - a make.fun entry.

The whole entry is one line (at most 140 characters): the excuse a
developer blurts out in the first second after deleting the production
database. It opens with the classic blurt "I can explain", then gives
the migration a perfectly reasonable alibi - staging and prod share a
password and a host - before the rule of three breaks on the third
item: they share a destiny, too. The joke lands on the last word, in
one breath, the way a real excuse does. This program's only job is to
deliver that text to /output/entry.txt, deterministically.
"""

import os
from pathlib import Path

TEXT = (
    "I can explain. The migration ran on prod because staging and "
    "prod share a password, a host, and \u2014 apparently \u2014 a destiny."
)

# The competition's gate: entry.txt must be UTF-8 text of 1 to 140
# characters, not only white space. Check here so a careless edit to
# TEXT fails loudly at build time instead of silently producing an
# entry that is never judged.
MAX_CHARS = 140


def check_text(text: str) -> None:
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"excuse is {len(text)} characters, gate allows 1-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("excuse must not be only white space")
    if "\n" in text:
        raise ValueError("excuse must be a single line")


def output_dir() -> Path:
    # In the grader's container the output is /output; outside it,
    # MAKEFUN_OUTPUT_DIR stands in for that directory.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    check_text(TEXT)
    target = output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
