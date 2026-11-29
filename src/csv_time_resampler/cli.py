from __future__ import annotations

import argparse
import csv
from datetime import datetime, timedelta
from pathlib import Path
from typing import Iterable

def parse_time(value: str) -> datetime:
    try:
        return datetime.fromisoformat(value.strip().replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError(f"invalid ISO timestamp: {value!r}") from exc

def resample(rows: list[tuple[datetime, float]], interval: timedelta, method: str) -> list[tuple[datetime, float]]:
    if not rows:
        return []
    rows.sort(key=lambda item: item[0])
    tz = rows[0][0].tzinfo
    if any(item[0].tzinfo != tz for item in rows):
        raise ValueError("timestamps must use a consistent timezone style")
    grouped: dict[datetime, list[float]] = {}
    for stamp, value in rows:
        grouped.setdefault(stamp, []).append(value)
    samples = [(stamp, sum(values) / len(values)) for stamp, values in sorted(grouped.items())]
    start, end = samples[0][0], samples[-1][0]
    result = []
    left = 0
    current = start
    while current <= end:
        while left + 1 < len(samples) and samples[left + 1][0] <= current:
            left += 1
        if samples[left][0] == current:
            value = samples[left][1]
        elif method == "ffill":
            value = samples[left][1]
        elif method == "nearest":
            if left + 1 < len(samples):
                a, b = samples[left], samples[left + 1]
                value = a[1] if current - a[0] <= b[0] - current else b[1]
            else:
                value = samples[left][1]
        else:
            if left + 1 >= len(samples):
                value = samples[left][1]
            else:
                a, b = samples[left], samples[left + 1]
                span = (b[0] - a[0]).total_seconds()
                ratio = (current - a[0]).total_seconds() / span
                value = a[1] + (b[1] - a[1]) * ratio
        result.append((current, value))
        current += interval
    return result

def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Resample one numeric CSV column at regular ISO timestamp intervals.")
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--time-column", default="timestamp")
    parser.add_argument("--value-column", default="value")
    parser.add_argument("--interval-minutes", type=int, required=True)
    parser.add_argument("--method", choices=("linear", "ffill", "nearest"), default="linear")
    args = parser.parse_args(argv)
    if args.interval_minutes < 1:
        parser.error("--interval-minutes must be positive")
    try:
        with args.input.open(newline="", encoding="utf-8-sig") as handle:
            reader = csv.DictReader(handle)
            if not reader.fieldnames or args.time_column not in reader.fieldnames or args.value_column not in reader.fieldnames:
                parser.error("CSV must contain the selected time and value columns")
            rows = [(parse_time(row[args.time_column]), float(row[args.value_column])) for row in reader]
        output = resample(rows, timedelta(minutes=args.interval_minutes), args.method)
        with args.output.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow([args.time_column, args.value_column])
            writer.writerows((stamp.isoformat(), f"{value:.10g}") for stamp, value in output)
    except (OSError, ValueError, TypeError) as exc:
        parser.error(str(exc))
    print(f"Wrote {len(output)} rows to {args.output}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
