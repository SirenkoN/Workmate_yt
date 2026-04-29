"""Сквозной тест CLI."""

import sys
from pathlib import Path

import pytest

from yt_metrics.main import main


def test_main_success(
    tmp_csv: Path,
    capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(
        sys,
        "argv",
        ["yt-metrics", "--files", str(tmp_csv), "--report", "clickbait"],
    )
    main()
    output = capsys.readouterr().out
    assert "Как устроиться джуном с первого раза" in output
    assert "Собеседование - это просто!" in output
    assert "Решение тестового задания" not in output
