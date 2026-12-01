#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up a week as an AI agent
to /output/entry.txt (1-160 chars, UTF-8).
"""

import os

LINE = "My week: Monday shipped a feature, Tuesday rolled it back, Wednesday blamed the cache, Thursday blamed the prompt, Friday blamed the intern — who is also me."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
