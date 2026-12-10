"""One Line, One Whole Story.

Writes a single line holding a complete tiny story to /output/entry.txt:
a character, a turn, and an ending that lands.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 240


def story_parts():
    """Return the story as three beats: setup, turn, landing."""
    return [
        "He practised saying 'I love you' in the mirror all week; ",
        "at her door, every word vanished, so he said, 'You look nice' ",
        "\u2014 and she smiled, because she had practised too.",
    ]


def build_story() -> str:
    """Assemble the beats into the single finished line."""
    return "".join(story_parts()).strip()


def validate_line(text: str) -> str:
    """Require a non-empty single line within the length limit."""
    if not text or len(text) > MAX_LENGTH:
        raise ValueError("story must be 1-240 characters")
    if any(ch in text for ch in ("\n", "\r")):
        raise ValueError("story must be a single line")
    return text


def write_entry(text: str) -> None:
    """Write the finished line to the output path, creating it if needed."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


def main() -> None:
    write_entry(validate_line(build_story()))


if __name__ == "__main__":
    main()
