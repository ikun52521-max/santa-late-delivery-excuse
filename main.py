"""Santa's late-delivery excuse, written to /output/entry.txt."""

from pathlib import Path

EXCUSE = (
    "Ho ho, sorry I'm late — Mrs. Claus changed the sleigh password, "
    "and 'hohoho123' was apparently too predictable for a man in red."
)


def emit() -> None:
    if not 1 <= len(EXCUSE) <= 140 or "\n" in EXCUSE:
        raise ValueError("excuse must be one line of 1-140 characters")
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
