#!/usr/bin/env python3
"""Writes one washing-machine joke to /output/entry.txt (Python 3.13 stdlib only)."""
import os

LINE = "I ate your sock again. Not because I'm hungry — because you keep sending me in alone and still expecting a pair. I'm a washing machine, not a matchmaker."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
