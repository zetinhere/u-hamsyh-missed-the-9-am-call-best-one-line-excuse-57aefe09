"""Missed the 9 AM Call? Best One-Line Excuse Wins.

Scores original one-line excuses on the published judging criteria --
believability, laugh, tightness and freshness -- and writes the winner
to /output/entry.txt. Deterministic, standard library only, no network.
"""

import os

# Each candidate: (line, believable, laugh, fresh) scored 0-10 by hand
# against the brief. Tightness is derived from length in score().
CANDIDATES = [
    ("Sorry — I locked myself out taking the bins out in socks, "
     "watching 9am happen through my own window.", 9, 9, 9),
    ("Sorry — I was trapped under a sleeping baby at 9, and every "
     "move threatened to restart the whole morning.", 10, 8, 8),
    ("Sorry — my cat brought a live mouse in at 8:58, so at 9 I was "
     "the entire pest-control department.", 9, 9, 8),
    ("Sorry — I burnt toast at 8:57 and spent 9am fanning the smoke "
     "alarm with the meeting agenda.", 9, 8, 8),
    ("Sorry — my toddler locked me in the bathroom at 8:59 and stood "
     "outside applauding her own work.", 7, 10, 9),
    ("Sorry — I read the invite in the wrong timezone; I was early "
     "for this call yesterday.", 8, 8, 8),
    ("Sorry — I was awake and dressed at 9, taking notes in the "
     "wrong meeting like a very committed stranger.", 8, 8, 9),
    ("Sorry — the washing machine flooded at 8:57, so I spent 9am "
     "mopping in my meeting shirt.", 9, 7, 7),
    ("Sorry — I joined muted, camera off, and gave a brilliant "
     "update to a frozen screen for six minutes.", 8, 7, 7),
    ("Sorry — my kid hid one shoe, so I spent 9am hopping round the "
     "house dressed for a meeting from the waist up.", 8, 8, 7),
    ("Sorry — I was ready at 8:55, then my toddler announced she "
     "needed the potty 'urgently, with a book'.", 9, 8, 7),
    ("Sorry — my laptop updated at 8:59 and spent the call telling "
     "me not to turn it off.", 9, 7, 5),
    ("Sorry — I took the dog out 'quickly' and he chose 8:59 to sit "
     "down in protest at a puddle.", 8, 7, 7),
    ("Sorry — I spilled coffee down my only clean shirt and spent "
     "9am in a jumper that says 'World's OKest Dad'.", 8, 8, 7),
    ("Sorry — I rehearsed my update in the shower, nailed it, then "
     "realised the call was not in the shower.", 7, 8, 8),
    ("Sorry — my neighbour locked her keys in with her baby inside, "
     "so 9am became me through her kitchen window.", 7, 8, 8),
    ("Sorry — I put my phone on Do Not Disturb for focus, then "
     "focused so hard I missed the thing.", 8, 7, 6),
    ("Sorry — I fell asleep on the nursery floor mid-story and woke "
     "up as the villain in a sticker book.", 8, 8, 8),
]


WORN = ("alarm", "traffic", "overslept", "snooze", "fell asleep")


def score(candidate):
    line, believable, laugh, fresh = candidate
    # Tightness: full marks around 80-105 chars, fading outside it.
    tight = 10 - max(0, abs(len(line) - 92) - 13) / 6
    # Criterion 1: the line must anchor itself to this 9am call.
    occasion = 4 if ("9am" in line or "at 9" in line) else 0
    # Criterion 5: worn standards lose unless twisted into something new.
    worn = 6 * sum(word in line.lower() for word in WORN)
    return believable * 3 + laugh * 3 + fresh * 2 + tight + occasion - worn


def main():
    line = max(CANDIDATES, key=score)[0]
    assert 1 <= len(line) <= 120 and "\n" not in line and line.strip()
    assert not any(word in line.lower() for word in WORN)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
