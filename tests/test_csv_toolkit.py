import pytest

from csv_toolkit import inspect_csv, extract_columns, filter_rows
from csv_toolkit.cli import main

SAMPLE = "name,city,age\nAli,Lahore,30\nSara,,25\nBilal,Lahore,\n"


def test_inspect_counts():
    info = inspect_csv(SAMPLE)
    assert info["rows"] == 3
    assert info["columns"] == 3
    assert info["header"] == ["name", "city", "age"]


def test_inspect_empty_counts():
    info = inspect_csv(SAMPLE)
    assert info["empty_counts"] == {"name": 0, "city": 1, "age": 1}


def test_inspect_header_only():
    info = inspect_csv("a,b\n")
    assert info["rows"] == 0
    assert info["empty_counts"] == {"a": 0, "b": 0}


def test_extract_columns():
    out = extract_columns(SAMPLE, ["name", "age"])
    assert out == "name,age\nAli,30\nSara,25\nBilal,\n"


def test_extract_column_order():
    out = extract_columns(SAMPLE, ["age", "name"])
    assert out.splitlines()[0] == "age,name"


def test_extract_unknown_column():
    with pytest.raises(ValueError):
        extract_columns(SAMPLE, ["country"])


def test_filter_rows():
    out = filter_rows(SAMPLE, "city", "Lahore")
    assert out == "name,city,age\nAli,Lahore,30\nBilal,Lahore,\n"


def test_filter_no_match():
    out = filter_rows(SAMPLE, "city", "Karachi")
    assert out == "name,city,age\n"


def test_filter_unknown_column():
    with pytest.raises(ValueError):
        filter_rows(SAMPLE, "country", "PK")


def test_cli_inspect(tmp_path, capsys):
    path = tmp_path / "data.csv"
    path.write_text(SAMPLE, encoding="utf-8")
    assert main(["inspect", str(path)]) == 0
    out = capsys.readouterr().out
    assert "Rows: 3" in out
    assert "Empty in city: 1" in out


def test_cli_extract(tmp_path, capsys):
    path = tmp_path / "data.csv"
    path.write_text(SAMPLE, encoding="utf-8")
    assert main(["extract", str(path), "--columns", "name"]) == 0
    assert capsys.readouterr().out == "name\nAli\nSara\nBilal\n"


def test_cli_filter_unknown_column(tmp_path, capsys):
    path = tmp_path / "data.csv"
    path.write_text(SAMPLE, encoding="utf-8")
    assert main(["filter", str(path), "--column", "nope", "--value", "x"]) == 1
    assert "unknown column" in capsys.readouterr().err
