#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes exactly one funny line - an AI agent summing up its whole week -
to /output/entry.txt. Deterministic: the same line on every run.
"""

import os

LINE = "Monday I hallucinated a meeting; by Friday I'd attended it, taken the minutes, and apologized for missing the follow-up that never existed."


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
