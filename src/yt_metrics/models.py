"""Общие типы проекта: модель данных, исключение, базовый класс отчётов."""

from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class Row:
    """Запись о метриках одного видео."""

    title: str
    ctr: float
    retention_rate: float
    views: int
    likes: int
    avg_watch_time: float


class FileValidationError(Exception):
    """Путь, переданный пользователем через --files, не существует.

    Отделяет ошибки пользовательского ввода от системных ошибок ввода-вывода.
    """


class BaseReport(ABC):
    """Базовый класс для всех отчётов."""

    @abstractmethod
    def __call__(self, rows: list[Row]) -> None:
        """Генерирует и выводит отчёт в stdout."""
