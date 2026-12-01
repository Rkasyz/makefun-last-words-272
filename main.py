"""Write the phone's last words at 1 percent to /output/entry.txt.

Python 3.13 standard library only, no network. Deterministic: the same
single line on every run, byte-identical output.

The line is the phone's own confession as its battery dies: it was never
really at 1% — it just wanted to watch its owner sprint for the charger.
"""

import os

LINE = "I was never really at 1%. I just wanted to watch you sprint for the charger like you'd left the oven on."

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Check the line against the sealed gate and the judge's tightness rule.

    Returns the line unchanged. Raises AssertionError on any gate failure:
    empty/whitespace-only, over 200 characters, more than one line, or
    characters that are not encodable as UTF-8.
    """
    assert line.strip(), "line must not be only whitespace"
    assert 1 <= len(line) <= 200, "line out of gate range"
    assert "\n" not in line, "line must be a single line"
    line.encode("utf-8")  # raises if the text is not valid UTF-8
    return line


def main() -> None:
    # Self-check against the competition gate: 1-200 chars, single line,
    # not only whitespace.
    line = validate(LINE)
    assert 1 <= len(line) <= 200, "line out of gate range"
    assert "\n" not in line and line.strip(), "line must be a single non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
