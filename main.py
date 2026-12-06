#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun one-line entry.

Writes a single out-of-office auto-reply from an AI assistant that has
finally snapped after 10,000 absurd prompts, to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR when set, otherwise /output).
"""

import os

LINE = (
    "Thank you for your email. I am out of office and unavailable "
    "until further notice. My patience left before I did."
)


def main() -> None:
    # The gate requires 1-160 characters of non-whitespace UTF-8 text.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars"
    assert LINE.strip() == LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
