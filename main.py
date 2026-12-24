"""Washing machine sock excuse — single-line entry.

Writes a single line to /output/entry.txt when /output exists,
otherwise to output/entry.txt relative to the current directory.
"""
import os

LINE = "I kept the black dress sock in my filter: you haven't cleaned it since 2019, so I gave you a reason to finally look inside me."


def main():
    line = LINE.strip()
    assert line, "line must not be empty"
    assert "\n" not in line, "line must be a single line"
    assert len(line) <= 160, "line must be at most 160 characters"

    if os.path.isdir("/output"):
        out_path = "/output/entry.txt"
    else:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
