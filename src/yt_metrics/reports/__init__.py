"""Реестр отчётов: связывает строковые ключи CLI с классами отчётов.

REGISTRY используется как sources of truth для argparse choices=REGISTRY —
новый ключ автоматически становится допустимым значением --report.
Для добавления отчёта: создать подкласс BaseReport, добавить запись в REGISTRY.
"""

from yt_metrics.models import BaseReport
from yt_metrics.reports.clickbait import ClickbaitReport

REGISTRY: dict[str, type[BaseReport]] = {
    "clickbait": ClickbaitReport,
}
