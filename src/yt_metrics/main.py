"""CLI-точка входа: связывает аргументы, загрузку данных и реестр отчётов."""

import argparse
import csv
import logging
import sys
from pathlib import Path

from yt_metrics.models import FileValidationError, Row
from yt_metrics.reports import REGISTRY

logging.basicConfig(
    level=logging.WARNING,
    format="%(levelname)s: %(message)s",
)


def parse_args() -> argparse.Namespace:
    """choices=REGISTRY связывает CLI с реестром: новый отчёт автоматически
    становится допустимым значением --report без правки парсера.

    При неизвестном отчёте argparse завершает процесс с кодом 2.
    """
    parser = argparse.ArgumentParser(prog="yt_metrics")
    parser.add_argument("--files", nargs="+", type=Path, required=True)
    parser.add_argument("--report", required=True, choices=REGISTRY)
    return parser.parse_args()


def load_rows(paths: list[Path]) -> list[Row]:
    """Единственная точка входа данных: только здесь строки CSV приводятся к типам Row.

    Бросает FileValidationError при отсутствии файла — остальные ошибки чтения
    не перехватываются, так как корректность содержимого гарантируется по ТЗ.
    """
    rows: list[Row] = []

    for path in paths:
        try:
            with path.open(encoding="utf-8") as file:
                reader = csv.DictReader(file)
                for row_data in reader:
                    rows.append(
                        Row(
                            title=row_data["title"].strip(),
                            ctr=float(row_data["ctr"]),
                            retention_rate=float(row_data["retention_rate"]),
                            views=int(row_data["views"]),
                            likes=int(row_data["likes"]),
                            avg_watch_time=float(row_data["avg_watch_time"]),
                        )
                    )
        except FileNotFoundError as e:
            raise FileValidationError(f"File not found: {path}") from e

    return rows


def main() -> None:
    args = parse_args()

    try:
        rows = load_rows(args.files)
    except FileValidationError as e:
        logging.error(e)
        sys.exit(1)

    REGISTRY[args.report]()(rows)


if __name__ == "__main__":
    main()
