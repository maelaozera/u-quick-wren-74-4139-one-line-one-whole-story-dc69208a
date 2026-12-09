"""One Line, One Whole Story.

Writes a single line holding a complete tiny story to /output/entry.txt:
a character, a turn, and an ending that lands.
"""

import os

STORY = (
    "He practised saying 'I love you' in the mirror all week; "
    "at her door, every word vanished, so he said, 'You look nice' "
    "\u2014 and she smiled, because she had practised too."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = STORY.strip()
    if not text or len(text) > 240:
        raise ValueError("story must be 1-240 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("story must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
