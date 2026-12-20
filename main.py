"""The Funniest Text Your Dog Would Send You: a one-line comedy bout.

The joke: the dog questions the whole fetch arrangement.
The line is written to entry.txt in the output directory.
"""

import os

LINE = "Please stop throwing the ball if you want it so badly."


def main():
    # Gate check: one line within the 160-character limit.
    assert "\n" not in LINE, "LINE must be a single line"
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
