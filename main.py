"""Cat's Out-of-Office: the cat's one-line auto-reply while its human vacations."""

import os

ENTRY = (
    "Auto-reply: My human is on vacation and left me in charge, so all "
    "meetings are cancelled, all deadlines are now naps, and urgent "
    "matters must arrive with tuna under the door."
)
MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
