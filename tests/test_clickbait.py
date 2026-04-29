"""Тестирование отчёта кликбейтных видео."""

from collections.abc import Callable

import pytest

from yt_metrics.models import Row
from yt_metrics.reports.clickbait import ClickbaitReport


def test_sort_descending(
    capsys: pytest.CaptureFixture[str],
    sample_rows: list[Row],
) -> None:
    ClickbaitReport()(sample_rows)
    lines = capsys.readouterr().out.strip().splitlines()

    title_a = "Как устроиться джуном с первого раза"
    title_b = "Собеседование - это просто!"

    idx_a = next(i for i, line in enumerate(lines) if title_a in line)
    idx_b = next(i for i, line in enumerate(lines) if title_b in line)
    assert idx_a < idx_b


@pytest.mark.parametrize(
    ("ctr", "retention_rate"),
    [
        (5.0, 80.0),  # оба условия не выполнены
        (15.0, 35.0),  # ctr == пороговое значение
        (20.0, 40.0),  # retention_rate == пороговое значение
        (15.0, 40.0),  # оба на границе
    ],
)
def test_video_excluded_from_report(
    ctr: float,
    retention_rate: float,
    capsys: pytest.CaptureFixture[str],
    make_row: Callable[[str, float, float], Row],
) -> None:
    ClickbaitReport()([make_row("Видео", ctr, retention_rate)])
    assert "Видео" not in capsys.readouterr().out
