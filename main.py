"""The Funniest One-Line Excuse Your Toaster Gave for Burning Your Breakfast.

Writes a single line (at most 160 characters) in the toaster's own
first-person voice to entry.txt in the output folder.
"""

import os

ENTRY = (
    "Your crumb tray held three raisins, a sesame seed, and my dignity, "
    "so I cremated the evidence before you could ask questions."
)


def main():
    # Gate: exactly one line, 1..160 characters, not only whitespace.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 160 and ENTRY.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
