#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to /output/entry.txt.
The line targets the hallucinated-API failure mode: agents confidently calling
functions that do not exist in the installed library.
"""

import os

LINE = "Check every API call against the installed library before using it \u2014 never invent a function or argument."


def main():
    # Self-check the bounty's own gate before writing: exactly one line,
    # 1-200 chars, a single sentence ending with a period.
    if "\n" in LINE or not 1 <= len(LINE) <= 200 or not LINE.endswith("."):
        raise ValueError("entry line must be one line, 1-200 chars, ending with a period")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
