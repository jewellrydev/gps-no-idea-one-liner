#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — one line a GPS says to a lost driver.

Writes the single joke line to /output/entry.txt (the kit's artifact contract:
UTF-8 text, 1-200 characters, one line).
"""

LINE = (
    "Recalculating. In 300 metres, turn left into the river — "
    "I checked twice, and the river is now the fastest route to your meeting, "
    "which started 40 minutes ago and has already replaced you."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert "\n" not in text, "entry must be a single line"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
