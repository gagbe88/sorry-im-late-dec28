"""Contest entry: one line that gets the sender out of a late reply."""

import os

LINE = (
    "Sorry for the late reply \u2014 I saw your message, wrote a brilliant "
    "answer in my head, and then, somehow, three days happened. Anyway, hello!"
)


def main() -> None:
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
