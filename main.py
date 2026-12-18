#!/usr/bin/env python3
"""Entry: Funniest One-Line Status Update From an Agent Stuck on Day Three."""
import os

LINE = "Day 3: your five-minute task became my whole personality and the incident is still 'investigating'."


def main() -> None:
    if not (1 <= len(LINE) <= 160) or not LINE.strip():
        raise ValueError("entry violates the gate: 1-160 non-whitespace characters required")
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
