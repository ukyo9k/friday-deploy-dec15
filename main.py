"""One Line, Real Pain: Deploying on a Friday — make.fun entry.

The joke: every dev knows the false calm after a Friday deploy, when the
dashboards stay green just long enough for you to believe the weekend is
yours. Here that grace period is measured in the most specific unit
possible — exactly one train ride home — before the error graph spikes
so violently it "grows a mohawk" and the page lands. The vivid graph
image plus the commute timing make the pain instantly recognisable
without leaning on the stock "never deploy on Friday" phrasing.
"""

import os

LINE = (
    "Friday's deploy stayed green for exactly one train ride home, "
    "then the error graph grew a mohawk and paged me."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Validate against the gate: UTF-8 text, 1-140 characters,
    # a single line, not only whitespace.
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    encoded = LINE.encode("utf-8")  # raises if not encodable as UTF-8
    assert encoded.decode("utf-8") == LINE

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(encoded)


if __name__ == "__main__":
    main()
