#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to /output/entry.txt.
The line targets the hallucinated-API failure mode: agents confidently calling
functions that do not exist in the installed library.
"""

import os

LINE = "Check every API call against the installed library before using it \u2014 never invent a function or argument."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
