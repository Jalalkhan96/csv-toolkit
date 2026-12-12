"""Command line interface for csv-toolkit."""
import argparse
import json
import sys

from .core import inspect_csv, extract_columns, filter_rows


def _read_input(path):
    if path and path != "-":
        with open(path, newline="", encoding="utf-8") as fh:
            return fh.read()
    return sys.stdin.read()


def main(argv=None):
    parser = argparse.ArgumentParser(prog="csv-toolkit", description="Inspect, extract and filter CSV files.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_inspect = sub.add_parser("inspect", help="row/column counts, header, empty counts")
    p_inspect.add_argument("file", nargs="?", default="-", help="CSV file (default: stdin)")
    p_inspect.add_argument("--json", action="store_true", help="output JSON")

    p_extract = sub.add_parser("extract", help="keep only selected columns")
    p_extract.add_argument("file", nargs="?", default="-")
    p_extract.add_argument("--columns", required=True, help="comma-separated column names")

    p_filter = sub.add_parser("filter", help="keep rows where a column equals a value")
    p_filter.add_argument("file", nargs="?", default="-")
    p_filter.add_argument("--column", required=True)
    p_filter.add_argument("--value", required=True)

    args = parser.parse_args(argv)
    try:
        text = _read_input(args.file)
        if args.command == "inspect":
            info = inspect_csv(text)
            if args.json:
                print(json.dumps(info, indent=2))
            else:
                print(f"Rows: {info['rows']}")
                print(f"Columns: {info['columns']}")
                print(f"Header: {', '.join(info['header'])}")
                for col, count in info["empty_counts"].items():
                    print(f"Empty in {col}: {count}")
        elif args.command == "extract":
            columns = [c.strip() for c in args.columns.split(",") if c.strip()]
            sys.stdout.write(extract_columns(text, columns))
        elif args.command == "filter":
            sys.stdout.write(filter_rows(text, args.column, args.value))
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
