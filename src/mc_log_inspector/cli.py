"""Command-line interface."""

import argparse
from .analyzer import analyze_file

def main() -> None:
    parser = argparse.ArgumentParser(
        prog="mc-log-inspector",
        description="Summarize warnings, errors and plugin activity in a Minecraft server log.",
    )
    parser.add_argument("logfile", help="Path to a Minecraft server log, e.g. logs/latest.log")
    parser.add_argument("--examples", type=int, default=5, help="Maximum warning/error examples (default: 5)")
    args = parser.parse_args()

    if args.examples < 0:
        parser.error("--examples cannot be negative")

    try:
        summary = analyze_file(args.logfile, example_limit=args.examples)
    except FileNotFoundError:
        parser.error(f"File not found: {args.logfile}")
    except OSError as exc:
        parser.error(f"Could not read log file: {exc}")

    print(f"\nMinecraft Log Inspector")
    print(f"File: {args.logfile}")
    print("-" * 34)
    print(f"Lines analyzed: {summary.total_lines}")
    print(f"INFO:          {summary.info}")
    print(f"WARN:          {summary.warnings}")
    print(f"ERROR/SEVERE:  {summary.errors}")
    print(f"Other:         {summary.other}")

    if summary.plugins:
        print("\nMost-mentioned plugin tags:")
        for name, count in summary.plugins.most_common(10):
            print(f"  {name}: {count}")

    if summary.examples:
        print("\nWarning/error examples:")
        for line in summary.examples:
            print(f"  {line}")

    if not summary.warnings and not summary.errors:
        print("\nNo warnings or errors were detected.")

if __name__ == "__main__":
    main()
