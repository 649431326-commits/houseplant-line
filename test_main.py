"""Self-test: gate limits, single line, plant voice anchors."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main import LINE  # noqa: E402


def test_gate() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip() == LINE
    assert "\n" not in LINE
    LINE.encode("utf-8")  # must be UTF-8 encodable


def test_on_subject() -> None:
    low = LINE.lower()
    assert "day 7" in low          # the week of neglect is felt
    assert "water" in low          # unwatered, explicitly
    assert "pot" in low            # unmistakably a houseplant
    assert LINE.endswith("too.")   # punchline is the last word, no tail
    assert len(LINE.encode("utf-8")) == len(LINE)  # plain ASCII, byte-safe


if __name__ == "__main__":
    test_gate()
    test_on_subject()
    print(f"ok: {len(LINE)} chars")
    print(LINE)
