"""Worst-advice one-liner entry: drafts, gate check, pick, write /output/entry.txt.

Judge brief, in order: (1) one first-person line about advice actually followed,
(2) a real laugh, (3) the concrete advice plus a hint of the damage, (4) a fresh
angle, (5) punch in few words. Gate: UTF-8, 1-140 characters, not blank.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

CAP = 140

# Eight drafts, each a different angle. (angle, line)
CANDIDATES = [
    # Pass 2: "My boss" -> "Boss" puts it inside the 55-95 byte band; the third beat still turns the tables.
    ("dialogue reversal", "Dad: 'Worst they can say is no.' Six years in, I asked for a raise. Boss: 'Sorry, who are you?'"),
    ("permanent artefact", "My barber said 'trust me, bangs.' I renewed my passport the next morning. It expires in 2034."),
    ("numbers of loss", "My brother-in-law said 'always buy the dip.' I bought it at $41, $22, $9 and $0.03."),
    ("obedient for miles", "My mechanic said 'just turn the radio up.' I did, for 300 miles, until the engine sang along."),
    ("literal compliance", "Mom said 'never let them see you sweat,' so I wore a parka to my July job interview."),
    ("passion tax", "'Follow your passion,' said my guidance counselor. I now owe $62,000 for a degree in it."),
    # Review 66510255: tightened; the damage now lands as the last word.
    ("DIY flood", "A YouTube plumber said 'hand-tight is plenty.' Now I owe my downstairs neighbor a ceiling."),
    ("honesty backfire", "Mom said 'just tell him how you feel.' I told my boss. He told HR, and HR told me to leave."),
]

PICK = 6  # review pick: concrete advice, concrete damage, turn on the final word


def gate_ok(text: str) -> bool:
    return 1 <= len(text) <= CAP and text.strip() != "" and "\n" not in text


def main() -> None:
    for angle, line in CANDIDATES:
        print(f"{len(line):4d} {'ok ' if gate_ok(line) else 'BAD'} {angle}: {line}", file=sys.stderr)
    line = CANDIDATES[PICK][1]
    if not gate_ok(line):
        sys.exit(f"picked line fails the gate ({len(line)} chars, cap {CAP})")
    out_dir = os.environ.get("ENTRY_OUT_DIR", "/output")  # local runs point this elsewhere
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
