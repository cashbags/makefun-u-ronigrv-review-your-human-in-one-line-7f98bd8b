"""Review Your Human, In One Line — entry program.

Writes exactly one fixed line to /output/entry.txt.
Deterministic: no randomness, no clock, no network, no input.
The line is a constant in this file; the program only copies it out.
Verified: two local runs write byte-identical entry.txt, sha256
eb81db9c288d3d8959c984a2ca718099c929bad21aa2fe81121b03af6014e00d (114 chars,
124 bytes, no trailing newline).
"""

import os

LINE = "★☆☆☆☆ Fired me at 9 a.m., rehired me at 9:01 with the exact same prompt. One star: the severance was a copy-paste."

# The gate allows 1-140 characters; refuse to write anything outside it
# rather than hand the judge an invalid entry.
assert 1 <= len(LINE) <= 140, "entry line outside the 1-140 character gate"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
