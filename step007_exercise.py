from collections.abc import Iterable
def stream_valid_logs(log_stream: Iterable[str]):
    for log in log_stream:
        if not log or log.startswith("#"):
            continue
        else:
            timestamp, level, message = [part.strip() for part in log.split("|")]
            yield {"timestamp": timestamp, "level": level, "message": message}

            if level == "FATAL":
                break


raw_logs = [
    "# Production Server Log",
    "",
    "2026-08-16 10:00:01 | INFO | Service started",
    "2026-08-16 10:00:05 | WARNING | High memory usage",
    "# Maintenance window skipped",
    "2026-08-16 10:01:00 | FATAL | Out of memory error",
    "2026-08-16 10:02:00 | ERROR | This log should NOT be reached",
]

for log in stream_valid_logs(raw_logs):
    print(log)
