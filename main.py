#!/usr/bin/env python3
"""One-line excuse entry.

Candidates considered:
1. Sorry I'm late - my calendar said 'work from home' and my couch filed a formal objection to me leaving.
2. My alarm went off, I negotiated a snooze treaty, and then both sides immediately violated it.
3. Sorry - I got stuck behind a duck family crossing, and cutting them off felt like a performance review I'd fail.
4. My train was on time, which caught me so off guard I had to sit down and miss it.
5. I left early, then remembered my badge, my keys, and finally my dignity - only found two of three.

Rubric (specific scene / one twist / plausible voice / funny on first
read / not a cliche, plus sayable to a manager and memorable):
1 couch objection: scene ok, twist ok, voice wry, but couch/work-from-home is well-worn.
2 snooze treaty: fresh metaphor, but no concrete scene and not very sayable to a manager.
3 duck family: best visual scene, sayable, but ducks-crossing is a familiar cute delay.
4 train on time: specific scene, single reversed-cliche twist (trains are supposed
  to be late), deadpan plausible voice, lands instantly, easy to say out loud.
5 badge/keys/dignity: good rule-of-three, but the dignity beat is a stock joke shape.
Winner: 4 - tightest twist, most memorable, most manager-sayable.
"""

import os

LINE = "Sorry I'm late: my train was actually on time, so I sat down in shock to watch it leave."
assert 1 <= len(LINE) <= 140 and LINE.strip()


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
