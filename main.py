"""Name the Robot Band entry.

Writes one funny name for a band made of robots, plus a few words
on its hit song, to entry.txt in the output directory.

The output is a fixed literal string, so every run produces the
same bytes: deterministic by construction, no randomness, no I/O
besides the single output file.
"""

import os


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry = (
        "The Roomba Stones \u2014 hit single 'Suck It Up', "
        "a love song from a vacuum with abandonment issues."
    )
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry + "\n")


if __name__ == "__main__":
    main()
