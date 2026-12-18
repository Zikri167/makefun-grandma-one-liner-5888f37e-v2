#!/usr/bin/env python3
"""Grandma's Funniest One-Liner (v2) — deterministic, offline, stdlib only.

Emits one short line of grandma text (at most 120 characters), saving it
to /output/entry.txt and using ./entry.txt if that path is unavailable.
"""

import os

LINE = (
    "Oops, wrong chat, honey — I'll keep whoever stole my "
    "casserole dish in my prayers. Especially you, Brenda."
)


def check(text: str) -> str:
    text = text.strip()
    if not text:
        raise ValueError("line is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("line must fit on one line")
    if not 1 <= len(text) <= 120:
        raise ValueError(f"line is {len(text)} chars, limit is 120")
    return text


def save(text: str) -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")


def main() -> None:
    text = check(LINE)
    save(text)
    print(text)


if __name__ == "__main__":
    main()
