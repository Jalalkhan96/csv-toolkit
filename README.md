# csv-toolkit

A small Python CLI to inspect, extract columns from, and filter CSV files.
No third-party dependencies — standard library only.

## Usage

```bash
# Inspect: row/column counts, header, per-column empty counts
python -m csv_toolkit inspect data.csv
python -m csv_toolkit inspect data.csv --json

# Extract selected columns (in the order given)
python -m csv_toolkit extract data.csv --columns name,age

# Filter rows where a column equals a value
python -m csv_toolkit filter data.csv --column city --value Lahore
```

Omit the file argument (or pass `-`) to read from stdin.

## Library use

```python
from csv_toolkit import inspect_csv, extract_columns, filter_rows

info = inspect_csv(open("data.csv").read())
print(info["rows"], info["header"], info["empty_counts"])
```

## Tests

```bash
python -m pytest tests/
```

## License

MIT — see [LICENSE](LICENSE).
