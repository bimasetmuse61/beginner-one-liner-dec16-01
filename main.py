"""Write one funny one-liner to /output/entry.txt."""

import os

LINE = (
    "I can't come in today because my cat sat on my keyboard, "
    "resigned on my behalf, and HR accepted it faster than any of my leave requests."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
