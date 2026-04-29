from collections.abc import Callable
from pathlib import Path

import pytest
from helpers import (
    CSV_HEADER,
    DEFAULT_AVG_WATCH_TIME,
    DEFAULT_LIKES,
    DEFAULT_VIEWS,
    row_to_csv_line,
)

from yt_metrics.models import Row


@pytest.fixture
def make_row() -> Callable[[str, float, float], Row]:
    """Фабрика Row с дефолтными значениями второстепенных полей.
    Принимает только те параметры, которые важны для конкретного теста.
    """

    def _factory(title: str, ctr: float, retention_rate: float) -> Row:
        return Row(
            title=title,
            ctr=ctr,
            retention_rate=retention_rate,
            views=DEFAULT_VIEWS,
            likes=DEFAULT_LIKES,
            avg_watch_time=DEFAULT_AVG_WATCH_TIME,
        )

    return _factory


@pytest.fixture
def sample_rows() -> list[Row]:
    return [
        Row(
            title="Как устроиться джуном с первого раза",
            ctr=20.0,
            retention_rate=30.0,
            views=DEFAULT_VIEWS,
            likes=DEFAULT_LIKES,
            avg_watch_time=DEFAULT_AVG_WATCH_TIME,
        ),
        Row(
            title="Собеседование - это просто!",
            ctr=16.0,
            retention_rate=35.0,
            views=DEFAULT_VIEWS,
            likes=DEFAULT_LIKES,
            avg_watch_time=DEFAULT_AVG_WATCH_TIME,
        ),
        Row(
            title="Решение тестового задания",
            ctr=8.0,
            retention_rate=85.0,
            views=DEFAULT_VIEWS,
            likes=DEFAULT_LIKES,
            avg_watch_time=DEFAULT_AVG_WATCH_TIME,
        ),
    ]


@pytest.fixture
def tmp_csv(tmp_path: Path, sample_rows: list[Row]) -> Path:
    content = CSV_HEADER + "".join(row_to_csv_line(row) for row in sample_rows)
    p = tmp_path / "test_data.csv"
    p.write_text(content, encoding="utf-8")
    return p
