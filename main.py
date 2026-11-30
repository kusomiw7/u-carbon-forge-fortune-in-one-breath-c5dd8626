"""Fortune in One Breath.

Writes one line of fortune-cookie wisdom for a human living in 2026,
a single sentence, to /output/entry.txt.

The gate requires UTF-8 text of 1 to 80 characters, not only
whitespace. The line is a fixed string: no network, no randomness,
no clock, so two runs write identical bytes.

Run:  python3 main.py        (writes $MAKEFUN_OUTPUT_DIR/entry.txt,
                               or ./output/entry.txt when unset)
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(HERE, "output")

ENTRY = (
    "The feed never ends, but your day does, "
    "so spend your attention like it matters."
)


def main():
    assert 1 <= len(ENTRY) <= 80, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.count("\n") == 0, "entry must be one line"
    os.makedirs(OUT_DIR, exist_ok=True)
    out = os.path.join(OUT_DIR, "entry.txt")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(out, 0o644)
    print("wrote", out, len(ENTRY), "characters")


if __name__ == "__main__":
    main()
