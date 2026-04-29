"""Тестирование загрузки данных из CSV-файлов."""

from pathlib import Path

import pytest
from helpers import CSV_HEADER, row_to_csv_line

from yt_metrics.main import load_rows
from yt_metrics.models import FileValidationError, Row


def test_load_rows_parses_fields_correctly(
    tmp_csv: Path,
    sample_rows: list[Row],
) -> None:
    rows = load_rows([tmp_csv])
    assert rows[0].title == sample_rows[0].title
    assert rows[0].ctr == sample_rows[0].ctr
    assert rows[0].retention_rate == sample_rows[0].retention_rate
    assert rows[0].views == sample_rows[0].views
    assert rows[0].likes == sample_rows[0].likes
    assert rows[0].avg_watch_time == sample_rows[0].avg_watch_time


def test_load_rows_merges_multiple_files(
    tmp_path: Path,
    sample_rows: list[Row],
) -> None:
    f1 = tmp_path / "a.csv"
    f2 = tmp_path / "b.csv"
    f1.write_text(CSV_HEADER + row_to_csv_line(sample_rows[0]), encoding="utf-8")
    f2.write_text(CSV_HEADER + row_to_csv_line(sample_rows[2]), encoding="utf-8")

    rows = load_rows([f1, f2])
    assert len(rows) == 2
    assert rows[0].title == sample_rows[0].title
    assert rows[1].title == sample_rows[2].title


def test_load_rows_missing_file_raises(tmp_path: Path) -> None:
    with pytest.raises(FileValidationError):
        load_rows([tmp_path / "nonexistent.csv"])
