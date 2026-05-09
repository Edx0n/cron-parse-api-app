from croniter import croniter
from datetime import datetime
import pytz

def parse_cron(expression: str) -> str:
    try:
        return str(croniter(expression))
    except Exception:
        return "Invalid cron expression"

def get_next_runs(expression: str, count: int = 10, tz: str = "UTC") -> list[str]:
    try:
        itr = croniter(expression, datetime.now(pytz.timezone(tz)))
        return [itr.get_next(datetime).isoformat() for _ in range(count)]
    except Exception:
        return []