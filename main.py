"""Funniest CAPTCHA One-Liner — entry program.

Writes one line to /output/entry.txt: what a CAPTCHA challenge says
to a human trying to prove they are not a robot.
Gate: UTF-8 text, 1 to 200 characters.
"""

import os

LINE = (
    "Select all squares with bicycles. Take your time, really. "
    "Humans panic, hesitate and second-guess; only a script clicks "
    "with that much confidence."
)


def main() -> None:
    line = " ".join(LINE.split())
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 200, f"line is {len(line)} characters"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)
    print(f"wrote entry.txt ({len(line)} characters)")


if __name__ == "__main__":
    main()
