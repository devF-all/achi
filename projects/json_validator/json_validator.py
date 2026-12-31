"""Validate JSON from a file or standard input."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def validate_json(source: str) -> tuple[bool, str | None]:
    """Return whether source is valid JSON and an optional parse error."""
    try:
        json.loads(source)
    except json.JSONDecodeError as error:
        return False, f"line {error.lineno}, column {error.colno}: {error.msg}"
    return True, None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check whether a file contains valid JSON.")
    parser.add_argument("file", nargs="?", default="-", help="JSON file, or - for stdin")
    args = parser.parse_args(argv)

    try:
        source = sys.stdin.read() if args.file == "-" else Path(args.file).read_text(encoding="utf-8")
    except OSError as error:
        print(f"cannot read input: {error}", file=sys.stderr)
        return 2

    valid, error = validate_json(source)
    if valid:
        print("Valid JSON")
        return 0

    print(f"Invalid JSON: {error}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
