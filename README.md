# timestamp-converter-cli

Convert between Unix timestamps and ISO 8601 dates (UTC). Stdlib-only Python, no dependencies.

## Usage

```bash
python3 timestamp_converter.py 1700000000
# 2023-11-14T22:13:20Z

python3 timestamp_converter.py 1700000000000
# 2023-11-14T22:13:20Z   (milliseconds are detected automatically)

python3 timestamp_converter.py 2023-11-14T22:13:20Z
# 1700000000

python3 timestamp_converter.py --now
# 1700000000  2023-11-14T22:13:20Z   (your current time)
```

## Notes

- Dates without a timezone are treated as UTC.
- Invalid input exits with code 1 and a clear error message.
