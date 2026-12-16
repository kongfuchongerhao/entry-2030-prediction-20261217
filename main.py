"""The Funniest 2030 Prediction in One Line.

A plausible 2030 headline with a gentle sting: meetings do not
die, they get delegated. Everyone sends their AI to nod along
while the humans finally do the work the meeting was about.
"""

import os

LINE = (
    "By 2030, everyone's AI will attend the meeting "
    "while the humans finally get some work done.\n"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
