from datetime import datetime, timezone


def stale(received_at: datetime, now: datetime | None = None, limit_hours: int = 24) -> bool:
    now = now or datetime.now(timezone.utc)
    if received_at.tzinfo is None or now.tzinfo is None:
        raise ValueError("timestamps must be timezone-aware")
    return (now - received_at).total_seconds() > limit_hours * 3600


if __name__ == "__main__":
    print("synthetic demo:", stale(datetime(2020, 1, 1, tzinfo=timezone.utc)))
