"""Wi-Fi Password Punchline Sprint entry.

Writes the chosen one-liner to /output/entry.txt as UTF-8 text
with no trailing newline, so the judge reads exactly the line
and nothing else.
"""

import os

LINE = (
    "After the breakup, we changed the Wi-Fi password so every "
    "device in the house had to forget the same person."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    """Validate the line and write it to the output file."""
    # Gate check: 1-140 characters, single line, no newline.
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    assert "\n" not in LINE, "entry must be a single line"

    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    # newline="" keeps the file free of any trailing newline.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)

    print(LINE)


if __name__ == "__main__":
    main()
