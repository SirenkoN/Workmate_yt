# Тестовое задание Workmate yt-metrics
## Добавление нового отчёта
1. Создать файл `reports/<report_name>.py` с классом, наследующим `BaseReport` и реализующим `__call__(self, rows: list[Row])`.
2. Импортировать и зарегистрировать в `reports/__init__.py`:
```python
from yt_metrics.reports.<report_name> import <ReportClass>
REGISTRY = {
    "clickbait": ClickbaitReport,
    "<report_name>": <ReportClass>,  # <- добавить
}
```
CLI автоматически станет принимать `--report <report_name>` как валидное значение.

## Запуск с 2 файлами:
<img src="images/yt_metrics2.jpg" alt="yt-metrics --files stats1.csv stats2.csv --report clickbait" width="1080">

## Запуск с 1 файлом, ошибкой в имени файла, ошибкой в названии отчета:
<img src="images/yt_metrics1.jpg" alt="yt_metrics" width="1080">

## Тесты

* **`test_cli.py`** — сквозной тест пайплайна.
* **`test_clickbait.py`** — 2 теста: сортировка результатов по убыванию CTR; исключение видео из отчёта — параметризовано на 4 граничных случая.
* **`test_load.py`** — 3 теста: парсинг всех полей строки, объединение нескольких файлов, выброс `FileValidationError` при отсутствии файла.

<img src="images/ruff_mypy_pytest.jpg" alt="pytest --cov=." width="1080">