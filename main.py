import os

PARTS = [
    "For years you've opened me at midnight, ",
    "eaten straight from my pot, ",
    "and called it 'just a taste.' ",
    "That was dinner.",
]
LINE = "".join(PARTS)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
