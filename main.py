"""Alarm clock excuse entry."""

import os

ENTRY = (
    "I skipped ringing because I saw your 7 a.m. meeting, hit snooze "
    "on myself, and chose being thrown over being blamed — we both "
    "deserved five more minutes."
)


def main() -> None:
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
