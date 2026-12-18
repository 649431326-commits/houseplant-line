"""Houseplant's One-Line Complaint: Comedy Sprint entry.

Drafts considered (voice: quiet guilt / brittle dignity / sarcasm / menace):
  - "No rush, but I've begun photosynthesizing spite."
  - "I've survived a week on vibes and spite. Neither is renewable."
  - "day 7: i licked condensation off the window like a raccoon. we need to talk."
  - "Seven days dry and I'm leaning toward the neighbour's window — she
     waters on schedule and asks about my day."
  - "Congrats, you've turned a fern into a tumbleweed with abandonment issues."
  - "It's been a week. I'm not mad, I'm just crisp."

Winner below, tightened after a first pass ("drafted my will and left you
the pot" -> "updated my will: you get the pot"): "updated" implies the
plant already had a will on file, which is funnier, and the three short
beats read like a real text. The week of neglect is explicit, the will
gives the plant brittle dignity, and "Don't kill that too" lands a second,
meaner laugh on the pot — the one part that cannot die.
"""

import os

LINE = "Day 7 without water. I've updated my will: you get the pot. Don't kill that too."


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
