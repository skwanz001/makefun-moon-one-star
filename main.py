"""The Moon Gets One Star — one-star review of the Moon, <= 120 chars.

Writes the review to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
Python 3.13 standard library only; the grading sandbox installs nothing.
"""

import os
from pathlib import Path

# The review. Strategy, per the judge's brief (most important first):
# 1. A complaint about the Moon itself, not a trip or a person.
# 2. Lands on first read: rating up front, grievance, punchline.
# 3. Reads like a real one-star review: stars + a genuine grievance.
# 4. Specific and surprising, NOT the obvious jokes (craters, cheese,
#    brightness). The Moon's one truly unique crime: it drags the whole
#    ocean away twice a day and calls it "tides". Only the Moon can do
#    that, so no other product could wear this review.
# 5. Every word earns its place; punchline ("Thief.") lands well
#    inside the 120-character limit.
REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 Dragged the ocean away twice a day "
    "and called it 'tides'. My beachfront room is now a mudflat. Thief."
)


def main() -> None:
    text = REVIEW.strip()
    if not 1 <= len(text) <= 120:
        raise SystemExit(f"review is {len(text)} chars, must be 1-120")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
