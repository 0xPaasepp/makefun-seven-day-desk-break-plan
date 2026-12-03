"""Seven-Day Desk-Break Plan (make.fun program/v1 entry).

Writes the plan text to /output/entry.txt. Pure standard library.
The plan is one short text: seven days, one routine a day of five
minutes or less, no equipment. Every routine names exact moves with
holds or reps, a time in the workday, eye rest, a posture cue and a
breathing reset. Every move is gentle, seated or desk-supported, with
no risky positions: no neck circles, no twists under load, no
backbends, nothing that needs supervision. Stop if anything hurts.
"""

import os
import sys

LINES = [
    "7-day desk-break plan: 5 min/day, no equipment. "
    "Eyes = gaze 20 ft away, 20 sec. "
    "Breath = in 4, out 6, x4. Gentle only; stop if it hurts.",
    "Mon 10:00 Neck: ear to shoulder 15 sec each side; "
    "shoulder rolls back x10; eyes; chin tucks x10; breath.",
    "Tue 11:00 Upper back: palms-forward press 15 sec x2; "
    "shoulder-blade squeezes x10; eyes; sit tall, shoulders down; breath.",
    "Wed 14:00 Hips and legs: hold desk, calf raises x10; "
    "ankle circles x10 each way; seated march x10; eyes; stand tall; breath.",
    "Thu 15:00 Wrists and hands: palm up, ease fingers back 15 sec each hand; "
    "finger spreads x10; eyes; sit tall, shake hands loose; breath.",
    "Fri 10:30 Posture: chin tucks x10; shoulder-blade squeezes x10; "
    "seated side bend 15 sec each side; eyes; screen at eye level; breath.",
    "Sat 11:00 Full body: neck tilts 15 sec each side; "
    "shoulder rolls x10; calf stretch 15 sec each leg; eyes; stand tall; breath x8.",
    "Sun 18:00 Slow reset: repeat your favourite day; "
    "sit tall, breathe in 4, out 6, x8; eyes; set 3 alarms for Mon.",
]

ENTRY = "\n".join(LINES)

OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")


def main() -> int:
    if not 1 <= len(ENTRY) <= 1000:
        print(f"entry is {len(ENTRY)} characters, outside the 1-1000 gate",
              file=sys.stderr)
        return 1
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print(f"wrote {OUTPUT_PATH} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
