import os

LINE = "Ho ho, sorry I'm late — Mrs. Claus changed the sleigh password, and 'hohoho123' was apparently too predictable for a man in red."


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
