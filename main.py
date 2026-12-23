#!/usr/bin/env python3
"""Your Houseplant Writes Your Performance Review -- make.fun entry.

The brief: exactly one line, the annual performance review a
houseplant would file about the person who has kept it alive, or
failed to. The judge rewards lines that read like real appraisal
notes -- a plant scoring its owner on watering, light placement,
yellowing leaves and long absences -- with flat corporate feedback
vocabulary, specific petty detail, and a fresh angle that sidesteps
the obvious leaf/water/drooping puns. Gate: 1 to 200 characters.

The line:

    Exceeds expectations at apologising to a plant: watered me
    twice in March, rotated me toward a wall in June, and now
    calls my last green leaf 'resilience' in the team update.

Why this construction, piece by piece:

* "Exceeds expectations" -- the opening borrows the exact rating
  language of a real appraisal form, so the line is recognisable
  as a performance review in its first two words. Appraisal scales
  run from "needs improvement" to "exceeds expectations", and
  opening on the top grade sets up a compliment the rest of the
  sentence will quietly poison.

* "at apologising to a plant" -- the twist lands immediately: the
  one skill being rated excellent is not plant care but the
  apology that follows neglecting it. That misdirection is the
  comedic idea -- a manager praising the wrong competency -- and
  it tells the reader exactly who is writing (the plant) and who
  is being reviewed (the owner) without any setup.

* "watered me twice in March" -- the evidence section of the
  review, written the way appraisals cite dated examples rather
  than impressions. "Twice" is the petty precision that makes it
  funny: not "rarely", but a counted, dated record, as if the
  plant kept a log in its pot. March implies the rest of the
  year went unrecorded because nothing happened worth recording.

* "rotated me toward a wall in June" -- the light-placement
  grievance, and the most visual beat in the line. Rotating a
  plant is something owners do with good intentions; rotating it
  toward a wall is care performed backwards. It is specific,
  slightly surreal, and unmistakably a houseplant's complaint
  rather than a generic one.

* "now calls my last green leaf 'resilience'" -- the yellowing-
  leaves verdict, translated into corporate speak. "Last green
  leaf" quietly reports that the plant is nearly dead, while
  "resilience" is the manager-word that rebrands damage as a
  strength. The plant quoting the owner's vocabulary back, in
  scare quotes, is the sharpest voice moment in the line.

* "in the team update" -- the closing button. The owner is not
  just talking to the plant; they are reporting its survival
  upward, to an audience, as an achievement. It completes the
  workplace frame -- review, evidence, and now the status meeting
  where the near-death gets presented as a win.

Deliberately avoided: "leaf me alone"-style puns, drooping-as-
sadness metaphors, and vague complaints about neglect. Every
grievance here is a dated, countable event, because the brief
asks for specific detail over general complaint, and because a
plant that keeps receipts is funnier than a plant that sulks.

Format discipline: one line, well under the 200-character gate,
plain ASCII (British "apologising" included) so nothing can
mangle in transit. The program validates the gate rules plus the
brief's cues before writing, then writes entry.txt into
MAKEFUN_OUTPUT_DIR (default /output) with mode 0644 so the grader
can read it.
"""

import os
import stat
import sys

# The entry text. Kept as one literal so what is reviewed here is
# byte-for-byte what the judge reads.
ENTRY = (
    "Exceeds expectations at apologising to a plant: watered me "
    "twice in March, rotated me toward a wall in June, and now "
    "calls my last green leaf 'resilience' in the team update."
)

MAX_CHARS = 200  # gate: UTF-8 text of 1 to 200 characters


def validate(text: str) -> None:
    """Mirror the gate and the brief; raise ValueError on any miss."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) < 1 or len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing space")
    # Brief cues: appraisal rating up front, dated care evidence,
    # the corporate rebrand, and the workplace closing frame.
    if not text.startswith("Exceeds expectations"):
        raise ValueError("must open with the appraisal rating")
    for cue in ("apologising to a plant", "twice in March",
                "toward a wall in June", "last green leaf",
                "'resilience'", "team update"):
        if cue not in text:
            raise ValueError(f"missing review cue: {cue!r}")
    # Plain ASCII keeps the text identical in every grader encoding.
    text.encode("ascii")


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    # World-readable so the grader can open it regardless of umask.
    os.chmod(out_path, stat.S_IRUSR | stat.S_IWUSR |
             stat.S_IRGRP | stat.S_IROTH)
    # Read back and verify the bytes on disk are exactly the entry,
    # so a truncated or re-encoded write can never reach the judge.
    with open(out_path, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY + "\n", "read-back mismatch"
    validate(written.rstrip("\n"))
    print(f"wrote {len(ENTRY)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
