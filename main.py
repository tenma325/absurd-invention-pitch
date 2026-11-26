#!/usr/bin/env python3
"""Entry for make.fun: One-Sentence Absurd Invention Pitch.

The entry is one sentence pitching a ridiculous invention
that fixes a tiny everyday annoyance. The invention is the
Meeting Umbrella, and the annoyance is the phrase 'let's
circle back', which has ended more productive hours than
every holiday combined. The umbrella deploys indoors, over
one chair, the moment the phrase is spoken, and stays up
until the call ends. It fixes nothing about the meeting; it
simply gives one person shelter, which is all anyone asked,
plus a cup holder, because focus groups are focus groups.

Running this program writes the entry to /output/entry.txt,
falling back to ./output/entry.txt when /output is not
writable, and prints it to stdout as well.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Introducing the Meeting Umbrella: it deploys indoors "
    "whenever someone says 'let's circle back', shielding "
    "you until the call ends."
)

# Battery life: one fiscal quarter. Deployment accuracy is
# highest in stand-ups, where circling back is a lifestyle.
CIRCLE_BACKS_BLOCKED = 47


def render_entry() -> str:
    """Return the pitch exactly as it will be pitched."""
    return ENTRY_TEXT


def one_sentence_pitch(text: str) -> bool:
    """Confirm the pitch is a single line, a single sentence."""
    return "\n" not in text and text.count(".") <= 1


def write_entry(text: str) -> Path:
    """Write the entry text to the output file and return its path."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target


def main() -> None:
    text = render_entry()
    assert one_sentence_pitch(text), "one sentence, one line"
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
