from yt_metrics.models import Row

CSV_HEADER = "title,ctr,retention_rate,views,likes,avg_watch_time\n"

DEFAULT_VIEWS = 10000
DEFAULT_LIKES = 500
DEFAULT_AVG_WATCH_TIME = 4.0


def row_to_csv_line(row: Row) -> str:
    return (
        f"{row.title},{row.ctr},{row.retention_rate},"
        f"{row.views},{row.likes},{row.avg_watch_time}\n"
    )
