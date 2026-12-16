#!/usr/bin/env python3
"""Convert between Unix timestamps and ISO 8601 dates. Stdlib only."""
import argparse
import sys
from datetime import datetime, timezone


def to_iso(ts: float) -> str:
    return datetime.fromtimestamp(ts, tz=timezone.utc).isoformat().replace("+00:00", "Z")


def main() -> int:
    p = argparse.ArgumentParser(description="Convert Unix timestamps to ISO 8601 (UTC) and back.")
    p.add_argument("value", nargs="?", help="Unix timestamp (seconds or milliseconds) or ISO 8601 date")
    p.add_argument("--now", action="store_true", help="print the current Unix timestamp and ISO date")
    args = p.parse_args()

    if args.now:
        now = datetime.now(tz=timezone.utc)
        print(f"{int(now.timestamp())}  {now.isoformat().replace('+00:00', 'Z')}")
        return 0
    if not args.value:
        p.error("give a timestamp or ISO date, or use --now")

    value = args.value.strip()
    try:
        number = float(value)
    except ValueError:
        number = None

    if number is not None:
        # Values past year 33658 in seconds are really milliseconds.
        if abs(number) > 1e11:
            number /= 1000.0
        try:
            print(to_iso(number))
        except (OverflowError, OSError, ValueError) as e:
            print(f"error: cannot convert timestamp {value}: {e}", file=sys.stderr)
            return 1
        return 0

    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        print(f"error: not a timestamp or ISO 8601 date: {value}", file=sys.stderr)
        return 1
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    print(int(dt.timestamp()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
