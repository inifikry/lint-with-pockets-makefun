"""Write one honest wallet line to /output/entry.txt."""

import os


LINE = (
    "Yesterday I was payday-rich. Then came rent, a $42 'quick' sushi order, "
    "$50 lent to Dan 'till Friday,' and the gym you haven't visited since "
    "February. Now I'm just lint with pockets."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
