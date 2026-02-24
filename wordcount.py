#!/usr/bin/env python3
"""Simple word/line/char counter — demo for Claude Code."""
import sys


def count(text: str) -> dict:
    return {
        "lines": text.count("\n"),
        "words": len(text.split()),
        "chars": len(text),
    }


def main():
    if len(sys.argv) > 1:
        with open(sys.argv[1]) as f:
            text = f.read()
    else:
        text = sys.stdin.read()

    stats = count(text)
    print(f"Lines: {stats['lines']}")
    print(f"Words: {stats['words']}")
    print(f"Chars: {stats['chars']}")


if __name__ == "__main__":
    main()
