"""Core CSV operations: inspect, extract columns, filter rows."""
import csv
import io


def _read_rows(text):
    reader = csv.DictReader(io.StringIO(text))
    header = reader.fieldnames or []
    rows = list(reader)
    return header, rows


def inspect_csv(text):
    """Return row/column counts, header and per-column empty counts."""
    header, rows = _read_rows(text)
    empty = {col: 0 for col in header}
    for row in rows:
        for col in header:
            if row.get(col) is None or str(row.get(col)).strip() == "":
                empty[col] += 1
    return {
        "rows": len(rows),
        "columns": len(header),
        "header": header,
        "empty_counts": empty,
    }


def extract_columns(text, columns):
    """Return CSV text containing only the selected columns, in order."""
    header, rows = _read_rows(text)
    missing = [c for c in columns if c not in header]
    if missing:
        raise ValueError(f"unknown column(s): {', '.join(missing)}")
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=columns, lineterminator="\n")
    writer.writeheader()
    for row in rows:
        writer.writerow({c: row.get(c, "") for c in columns})
    return out.getvalue()


def filter_rows(text, column, value):
    """Return CSV text with only rows where column equals value (exact)."""
    header, rows = _read_rows(text)
    if column not in header:
        raise ValueError(f"unknown column: {column}")
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=header, lineterminator="\n")
    writer.writeheader()
    for row in rows:
        if str(row.get(column, "")) == value:
            writer.writerow({c: row.get(c, "") for c in header})
    return out.getvalue()
