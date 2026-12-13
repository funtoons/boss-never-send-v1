"""One line to your boss you'd never send."""

import os

ENTRY = (
    "You said 'we're family' at the Christmas party and laid off 40 of us "
    "in January, so yes, Dad, I remember exactly how this family works."
)


def main() -> None:
    # Gate: 1-200 characters of UTF-8 text.
    assert 1 <= len(ENTRY) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
