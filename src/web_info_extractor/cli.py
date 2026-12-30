"""Command-line interface for web-info-extractor."""

import argparse
import sys

from .extractor import ExtractionError, WebInfoExtractor, format_result


def main(argv: list[str] | None = None) -> int:
    """Run the CLI and return an exit status code."""
    parser = argparse.ArgumentParser(
        description="Extract title and deduplicated absolute links from a web page."
    )
    parser.add_argument("url", help="URL of the page to inspect")
    parser.add_argument(
        "--timeout", type=float, default=10.0, help="HTTP timeout in seconds"
    )
    args = parser.parse_args(argv)
    try:
        result = WebInfoExtractor(timeout=args.timeout).extract(args.url)
    except ExtractionError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    print(format_result(result))
    return 0
