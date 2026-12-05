"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single brutal roast of my own Wi-Fi to entry.txt.
The line is the whole entry: one breath, one betrayal, no mercy.
"""

import os

# The roast, built in three beats so it lands in one breath:
#   1. The lie -- full bars, nothing loading (the betrayal everyone knows).
#   2. The comparison -- a gaslighting ex in a plastic box (fresh, personal).
#   3. The twist -- it only loves me in one corner, then ghosts me
#      everywhere else (the router-that-works-in-one-corner complaint,
#      turned into the punchline).
ROAST = (
    "My Wi-Fi shows full bars while loading nothing \u2014 a gaslighting "
    "ex in a plastic box, promising the world from one corner of the "
    "flat and ghosting me everywhere else."
)


def check_line(line):
    """Gate self-check: 1-180 chars, a single line, not only whitespace."""
    if not line or line != line.strip():
        return False
    if "\n" in line or "\r" in line:
        return False
    if any(ord(ch) < 32 for ch in line):
        return False
    if not 1 <= len(line) <= 180:
        return False
    return True


def main():
    if not check_line(ROAST):
        raise ValueError("roast line fails the gate: %r" % ROAST)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ROAST)


if __name__ == "__main__":
    main()
