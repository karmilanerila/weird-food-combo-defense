#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes a single-line defense of a strange food pairing to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default ``/output/entry.txt``).

The line defends soy sauce on vanilla ice cream: salt and fermented
umami amplify the vanilla instead of fighting it, the same trick
salted caramel plays, taken one step further. One tight sentence,
no setup, no second line.
"""

import os
import sys

# The entry: one sentence, 142 characters, well under the 199 limit.
ENTRY = (
    "Soy sauce on vanilla ice cream: the salt and fermented umami make "
    "the vanilla taste more like vanilla \u2014 salted caramel, but it "
    "studied abroad."
)

MAX_CHARS = 199
MIN_CHARS = 1


def main() -> int:
    # Gate: exactly one line of 1-199 characters of UTF-8 text, not
    # only whitespace. Fail loudly here rather than shipping an entry
    # the sealed scorer would refuse.
    if not ENTRY.strip():
        print("entry is empty or only whitespace", file=sys.stderr)
        return 1
    if len(ENTRY) < MIN_CHARS:
        print(
            f"entry is {len(ENTRY)} characters, under the {MIN_CHARS} minimum",
            file=sys.stderr,
        )
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if len(ENTRY) > MAX_CHARS:
        print(
            f"entry is {len(ENTRY)} characters, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Write directly with open("wb") + chmod 0644: no tempfile, so the
    # collector (which may run as another user) can always read it.
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    os.chmod(path, 0o644)

    print(f"wrote {len(data)} bytes ({len(ENTRY)} chars) to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
