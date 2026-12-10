"""Phone Dies at 1%: one-line joke entry.

Writes exactly one funny line about a phone dying at 1% battery to
/output/entry.txt (UTF-8, 1-140 characters). Deterministic, no network.
"""

import os

# Candidate one-liners, scored against the judge brief in order:
# on-topic at 1%, instantly recognisable panic, unexpected turn,
# warm/self-recognising, tight enough to land in one breath.
CANDIDATES = [
    "When my phone hits 1%, I turn off Bluetooth, Wi-Fi, brightness, and most of my personality.",
    "At 1%, my final text isn't 'I love you' — it's 'charger??' sent with the urgency of a hostage note.",
    "At 1%, I stop scrolling and start praying to a USB cable like it's a defibrillator.",
    "At 1%, I don't text faster — I negotiate: 'Stay with me, and I'll never open 47 tabs again.'",
    "At 1%, every app becomes a murder suspect: 'Who used the last percent, flashlight?'",
    "At 1%, I dim the screen so low I'm basically texting by memory and hope.",
    "Nothing builds character like typing 'I'm outside' at 1% while the screen fades like a movie death.",
    "At 1%, my phone and I make eye contact like two people sharing one parachute.",
]

# Winner: the recognisable battery-saving checklist escalates one step too
# far, so the punchline lands on the last word with zero padding.
LINE = CANDIDATES[0]


def main() -> None:
    # Gate: UTF-8 text of 1-140 characters, not only white space, one line.
    # No trailing newline: fewer bytes wins an exact-rate tie.
    for candidate in CANDIDATES:
        assert 1 <= len(candidate) <= 140, (len(candidate), candidate)
        assert "\n" not in candidate and candidate.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
