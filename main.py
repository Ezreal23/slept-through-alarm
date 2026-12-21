"""Write a one-line excuse for sleeping through an alarm to /output/entry.txt."""

import os

LINE = (
    "Sorry, the alarm did wake me at seven — I sat down to put my socks "
    "on and woke up at nine still holding one sock."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
