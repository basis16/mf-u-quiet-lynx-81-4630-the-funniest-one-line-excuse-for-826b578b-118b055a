"""Write a one-line excuse for forgetting a birthday."""

import os

LINE = (
    "I remembered at 3 a.m., wrote it on my hand so I wouldn't forget, "
    "then washed my hands like a responsible adult."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
