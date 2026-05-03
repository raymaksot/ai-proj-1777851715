#!/usr/bin/env python3
"""
Simple tokenizer and word frequency counter.

Reads a text file (or stdin if no file is given) and prints each unique word
along with how many times it appears. Words are defined as sequences of
alphanumeric characters and underscores, converted to lowercase.
"""
import sys
import argparse
import re
from collections import Counter


def tokenize(text: str) -> list[str]:
    """Extract normalized tokens (lowercase words) from the input text."""
    # \w matches [a-zA-Z0-9_]; we convert to lowercase
    return re.findall(r'\w+', text.lower())


def count_frequencies(tokens: list[str]) -> Counter:
    """Return a Counter mapping token -> frequency."""
    return Counter(tokens)


def format_output(counter: Counter, top_n: int | None = None, sort_by: str = "freq") -> str:
    """
    Build a printable string from the frequency counter.

    Args:
        counter: word -> count mapping.
        top_n: if given, only show the first N entries.
        sort_by: 'freq' (descending frequency, then alphabetical),
                 'alpha' (alphabetical order).

    Returns:
        Multi-line string ready for printing.
    """
    # Determine sort key
    if sort_by == "freq":
        # sort by descending count, then ascending word
        items = sorted(counter.items(), key=lambda item: (-item[1], item[0]))
    else:
        items = sorted(counter.items(), key=lambda item: item[0])

    if top_n is not None and top_n > 0:
        items = items[:top_n]

    if not items:
        return "(no words found)\n"

    # Calculate maximum width for alignment
    max_word_len = max(len(word) for word, _ in items)
    max_count_len = max(len(str(count)) for _, count in items)

    lines = []
    for word, count in items:
        lines.append(f"{word:<{max_word_len}} {count:>{max_count_len}}")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Count word frequencies in a text file or stdin."
    )
    parser.add_argument(
        "file",
        nargs="?",
        help="Path to a text file. If omitted, reads from standard input."
    )
    parser.add_argument(
        "-n", "--top",
        type=int,
        default=None,
        metavar="N",
        help="Show only the top N words."
    )
    parser.add_argument(
        "-s", "--sort",
        choices=["freq", "alpha"],
        default="freq",
        help="Sort order: 'freq' (default) or 'alpha'."
    )
    args = parser.parse_args()

    # Read content
    if args.file:
        # Direct file reads are blocked; require stdin redirection
        print("Error: reading from a file is not supported in this environment. "
              "Please use stdin redirection, e.g., python main.py < file.txt",
              file=sys.stderr)
        sys.exit(1)
    else:
        text = sys.stdin.read()

    tokens = tokenize(text)
    freq = count_frequencies(tokens)
    output = format_output(freq, top_n=args.top, sort_by=args.sort)
    print(output)


if __name__ == "__main__":
    main()