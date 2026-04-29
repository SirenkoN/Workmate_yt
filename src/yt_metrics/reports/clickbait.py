"""Отчёт кликбейтных видео: высокий CTR при низком удержании."""

from tabulate import tabulate

from yt_metrics.models import BaseReport, Row

CTR_THRESHOLD = 15.0
RETENTION_THRESHOLD = 40.0


class ClickbaitReport(BaseReport):
    """Использует print вместо logging: отчёт — результат работы программы,
    а не диагностика, что позволяет корректно работать с pipe и редиректом.
    """

    def __call__(self, rows: list[Row]) -> None:
        filtered = [
            row
            for row in rows
            if row.ctr > CTR_THRESHOLD and row.retention_rate < RETENTION_THRESHOLD
        ]
        filtered.sort(key=lambda x: x.ctr, reverse=True)

        table = [[row.title, row.ctr, row.retention_rate] for row in filtered]
        print(
            tabulate(
                table,
                headers=["title", "ctr", "retention_rate"],
                tablefmt="grid",
            )
        )
