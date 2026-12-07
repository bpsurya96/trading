"""CLI utility to download Nifty Spot, India VIX, and Rolling Options from DhanHQ v2 Data APIs."""

from __future__ import annotations

import argparse
import csv
import json
from datetime import date, timedelta
from pathlib import Path

from backtester.dhan_client import DhanConfig, DhanDataClient, save_dhan_dataset


def _load_date_int_csv(path: Path, value_col: str) -> dict[date, int]:
    mapping: dict[date, int] = {}
    with path.open("r", newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            mapping[date.fromisoformat(row["date"].strip())] = int(row[value_col].strip())
    return mapping


def _load_expiry_csv(path: Path) -> dict[date, date]:
    mapping: dict[date, date] = {}
    with path.open("r", newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            mapping[date.fromisoformat(row["date"].strip())] = date.fromisoformat(row["expiry"].strip())
    return mapping


def _default_weekday_expiry_map(start_date: date, end_date: date, expiry_weekday: int = 3) -> dict[date, date]:
    """Generate calendar lookup mapping each date to upcoming target weekday (default Thursday=3).

    For historical backtests across holiday weeks or NSE expiry-day regime changes (Tue vs Thu),
    pass --expiry-csv for exact NSE expiry dates.
    """
    out: dict[date, date] = {}
    cur = start_date
    while cur <= end_date:
        days_ahead = (expiry_weekday - cur.weekday()) % 7
        out[cur] = cur + timedelta(days=days_ahead)
        cur += timedelta(days=1)
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description="Download historical Nifty data via DhanHQ v2 Data API.")
    parser.add_argument("--start", required=True, help="Start date YYYY-MM-DD")
    parser.add_argument("--end", required=True, help="End date YYYY-MM-DD")
    parser.add_argument("--out-dir", default="data/nifty_dhan", help="Output CSV directory (gitignored)")
    parser.add_argument("--env-file", default=".env", help="Path to local .env containing DHAN_ACCESS_TOKEN")
    parser.add_argument("--interval", default="1", choices=["1", "5", "15"], help="Rolling option candle interval")
    parser.add_argument("--offsets", default="ATM-2,ATM-1,ATM,ATM+1,ATM+2", help="Comma-separated strike offsets")
    parser.add_argument("--lot-sizes-csv", default=None, help="Optional CSV (date,lot_size) to copy/filter")
    parser.add_argument("--expiry-csv", default=None, help="Optional CSV (date,expiry) for exact expiry dates")
    args = parser.parse_args()

    start_d = date.fromisoformat(args.start)
    end_d = date.fromisoformat(args.end)
    config = DhanConfig.from_env(args.env_file)
    client = DhanDataClient(config)

    expiry_map = (
        _load_expiry_csv(Path(args.expiry_csv))
        if args.expiry_csv
        else _default_weekday_expiry_map(start_d, end_d)
    )
    lot_map = _load_date_int_csv(Path(args.lot_sizes_csv), "lot_size") if args.lot_sizes_csv else None
    offsets = tuple(x.strip() for x in args.offsets.split(",") if x.strip())

    stats = save_dhan_dataset(
        client=client,
        out_dir=args.out_dir,
        start_date=start_d,
        end_date=end_d,
        expiry_map=expiry_map,
        strike_offsets=offsets,
        option_interval=args.interval,
        lot_sizes_by_date=lot_map,
    )
    print(json.dumps(stats, indent=2))


if __name__ == "__main__":
    main()
