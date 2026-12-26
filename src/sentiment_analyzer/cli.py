"""Command-line interface for the sentiment analyzer.

Examples:
    python -m sentiment_analyzer.cli "I love this product!"
    python -m sentiment_analyzer.cli --json "Not bad at all"
    python -m sentiment_analyzer.cli            # interactive mode
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict

from .core import SentimentResult, analyze


def _print_result(result: SentimentResult) -> None:
    print(result.summary())
    if result.matched_words:
        print("Words that drove the result:")
        for word in result.matched_words:
            note = " (negated)" if word.negated else ""
            print(f"  {word.word}: {word.contribution:+.2f}{note}")
    else:
        print("No known sentiment words found, so the text reads as neutral.")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Analyze whether a piece of text is positive, "
        "negative or neutral."
    )
    parser.add_argument(
        "text", nargs="*", help="Text to analyze. Omit for interactive mode."
    )
    parser.add_argument(
        "--json", action="store_true", help="Print the result as JSON."
    )
    args = parser.parse_args(argv)

    if args.text:
        result = analyze(" ".join(args.text))
        if args.json:
            print(json.dumps(asdict(result), indent=2))
        else:
            _print_result(result)
        return 0

    print("Sentiment Analyzer — type a sentence, or 'quit' to exit.")
    while True:
        try:
            line = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return 0
        if line.lower() in {"quit", "exit"}:
            return 0
        if line:
            _print_result(analyze(line))


if __name__ == "__main__":
    sys.exit(main())
