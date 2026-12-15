"""One Line, Real Pain: Deploying on a Friday — make.fun entry.

The joke: every dev knows the false calm after a Friday deploy, when the
dashboards stay green just long enough for you to believe the weekend is
yours. Here that grace period is measured in the most specific unit
possible — exactly one train ride home — before the error graph spikes
so violently it "grows a mohawk" and the page lands. The vivid graph
image plus the commute timing make the pain instantly recognisable
without leaning on the stock "never deploy on Friday" phrasing.

Gate compliance: the entry line below is 110 characters, inside the
competition's 1-140 character limit, and it is a single line of
UTF-8 text with no leading or trailing whitespace. This script is
deliberately boring around that one funny line: it validates the
line against every gate condition, then writes it verbatim (no
trailing newline added) to /output/entry.txt, creating the output
directory first if it does not exist. Any gate violation raises an
AssertionError with a descriptive message instead of writing a bad
entry, so a broken edit can never silently produce an invalid file.
"""

import os

LINE = (
    "Friday's deploy stayed green for exactly one train ride home, "
    "then the error graph grew a mohawk and paged me."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> bytes:
    """Check the entry line against every gate condition.

    Returns the UTF-8 encoding to write. Raises AssertionError with a
    descriptive message naming the exact violation, so failures are
    obvious from the traceback alone.
    """
    assert isinstance(line, str), f"line must be str, got {type(line).__name__}"
    assert line != "", "line must not be empty (gate minimum is 1 character)"
    assert line.strip() != "", "line must not be blank / only whitespace"
    assert line == line.strip(), "line must not have leading/trailing whitespace"
    assert "\n" not in line, "line must be a single line (found '\\n')"
    assert "\r" not in line, "line must be a single line (found '\\r')"
    assert len(line) >= 1, f"line is {len(line)} chars, gate minimum is 1"
    assert len(line) <= 140, f"line is {len(line)} chars, gate maximum is 140"
    encoded = line.encode("utf-8")  # raises if not encodable as UTF-8
    assert encoded.decode("utf-8") == line, "line does not round-trip as UTF-8"
    return encoded


def main() -> None:
    encoded = validate(LINE)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(encoded)


if __name__ == "__main__":
    main()
