"""Master Password, Locked Inside Itself: a self-incriminating bug line.

The reporter changed the one password that unlocks every other password,
forgot it, and had helpfully stored the only copy inside the vault it
unlocks. Stdlib only.
"""

import os

LINE = (
    "BUG: Password manager won't autofill the master password "
    "I changed, forgot, and stored inside the password manager."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
