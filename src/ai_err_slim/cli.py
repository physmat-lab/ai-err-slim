"""Command-line entry point for ai-err-slim."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from ai_err_slim.core import slim_log


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="ai-err-slim",
        description="Compress verbose compiler/runtime error logs into compact LLM-ready diagnostics.",
    )
    parser.add_argument(
        "file",
        nargs="?",
        help="Optional log file path. Reads from stdin when omitted.",
    )
    parser.add_argument(
        "-n",
        "--max-lines",
        type=int,
        default=12,
        help="Maximum diagnostic lines to keep (default: 12).",
    )
    parser.add_argument(
        "--no-stats",
        action="store_true",
        help="Omit compression summary header.",
    )
    args = parser.parse_args(argv)

    if args.file:
        text = Path(args.file).read_text(encoding="utf-8", errors="replace")
    else:
        text = sys.stdin.read()

    result = slim_log(text, max_lines=args.max_lines, include_stats=not args.no_stats)
    sys.stdout.write(result.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
