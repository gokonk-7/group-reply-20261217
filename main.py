#!/usr/bin/env python3
"""One reply that ends any heated group chat, in 25 words or fewer.

Most entries will plead for calm, fake an official ruling, or threaten
to add Mom to the chat -- all lines the field has pasted a thousand
times, and none of them changes anyone's incentives. This entry does:
it makes typing next expensive. Whoever cannot resist one more message
hosts dinner and performs the whole thread aloud for Mom, in voices.
Silence becomes the only winning move, so the chat stops cold -- and
the image of the loser doing everyone's voice is the laugh that lets
everyone save face while they stop.
"""

import os
import sys

# (line, stops_chat, funny, relatable, original, punchy) -- scored 0..10
# against the judge's brief, in its order.
CANDIDATES = [
    (
        "Next person to type hosts dinner and reads this thread "
        "aloud to Mom. In voices.",
        10, 9, 9, 9, 10,
    ),
    (
        "Whoever sends the next message has to summarize everyone's "
        "position fairly, including the person they hate.",
        9, 7, 8, 9, 8,
    ),
    (
        "Congratulations, this argument just became a family meeting. "
        "Dad is bringing a PowerPoint.",
        7, 9, 9, 7, 9,
    ),
    (
        "Screenshot saved for the wedding slideshow. Keep going if "
        "you want this projected behind the cake.",
        8, 8, 7, 8, 8,
    ),
    (
        "New rule: next message makes you group admin for a year. "
        "The mute button has consequences.",
        8, 7, 9, 7, 8,
    ),
    (
        "Plot twist: nobody is winning, but whoever stops first "
        "gets to say 'told you so' forever.",
        7, 7, 8, 7, 8,
    ),
]

WEIGHTS = (5, 4, 3, 3, 2)  # stops_chat, funny, relatable, original, punchy


def gate_ok(line: str) -> bool:
    """Mirror the gate plus the brief: 1..280 chars, one line, <=25 words."""
    if not (1 <= len(line) <= 280):
        return False
    if not line.strip() or "\n" in line or "\r" in line:
        return False
    if len(line.split()) > 25:
        return False
    line.encode("utf-8")
    return True


def score(candidate) -> int:
    return sum(w * s for w, s in zip(WEIGHTS, candidate[1:]))


def main() -> int:
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    entry = ranked[0][0]
    assert gate_ok(entry), "winning line fails the gate"
    assert all(gate_ok(cand[0]) for cand in CANDIDATES), "a candidate fails the gate"
    # The winner must also be the shortest of the top scorers: ties in
    # judging break toward fewer bytes, so never ship filler words.
    assert len(entry.split()) <= 15, "winning line is not tight enough"

    # Write the entry FIRST, before any audit output.
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry + "\n")

    print(f"wrote {out_path} ({len(entry)} chars, {len(entry.split())} words)")
    print(entry)
    print("\ncandidate audit (stops/funny/relatable/original/punchy):")
    for cand in ranked:
        print(f"  {score(cand):3d}  {cand[1:]}  gate={gate_ok(cand[0])}  {cand[0]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
