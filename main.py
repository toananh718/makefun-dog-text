"""The Funniest Text Your Dog Would Send You: a one-line comedy bout.

The joke: the dog questions the whole fetch arrangement.
The line is written to entry.txt in the output directory.
"""

import os

LINE = "Please stop throwing the ball if you want it so badly."


def main():
    # Gate check: one clean line within the 160-character limit.
    # Reject surrounding whitespace, tabs, and control characters so the
    # written entry matches the displayed line exactly.
    assert "\n" not in LINE and "\r" not in LINE and "\t" not in LINE
    assert LINE == LINE.strip(), "LINE must not have surrounding whitespace"
    assert all(ch.isprintable() for ch in LINE), "LINE must be printable"
    assert 1 <= len(LINE) <= 160, "LINE must be 1-160 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = os.path.join(out_dir, "entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.replace(tmp_path, os.path.join(out_dir, "entry.txt"))
    print(LINE)


if __name__ == "__main__":
    main()
