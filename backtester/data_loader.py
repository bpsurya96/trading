"""Pluggable market data store abstractions and local CSV loader."""

from __future__ import annotations

import csv
from abc import ABC, abstractmethod
from collections import defaultdict
from datetime import date, datetime
from decimal import Decimal
from pathlib import Path
from typing import Iterable, Literal, Optional

from backtester.models import Bar, DailyContext, OptionBar, OptionType


class ContractSpecMissingError(RuntimeError):
    """Raised when contract lot size is missing for a requested trading date."""


def _parse_datetime(raw: str) -> datetime:
    raw = raw.strip()
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d %H:%M", "%d-%m-%Y %H:%M:%S"):
        try:
            return datetime.strptime(raw, fmt)
        except ValueError:
            continue
    return datetime.fromisoformat(raw)


def _parse_date(raw: str) -> date:
    raw = raw.strip()
    for fmt in ("%Y-%m-%d", "%d-%m-%Y"):
        try:
            return datetime.strptime(raw, fmt).date()
        except ValueError:
            continue
    return date.fromisoformat(raw)


def resample_bars(bars_1m: Iterable[Bar], minutes: int) -> list[Bar]:
    """Deterministically aggregate IST 1m bars into N-minute bars anchored at 09:15."""
    ordered = sorted(bars_1m, key=lambda b: b.timestamp)
    if minutes == 1:
        return ordered
    buckets: dict[datetime, list[Bar]] = defaultdict(list)
    for bar in ordered:
        mins_since_0915 = (bar.timestamp.hour * 60 + bar.timestamp.minute) - (9 * 60 + 15)
        if mins_since_0915 < 0:
            continue
        bucket_idx = mins_since_0915 // minutes
        bucket_start_mins = (9 * 60 + 15) + bucket_idx * minutes
        bh, bm = divmod(bucket_start_mins, 60)
        b_ts = bar.timestamp.replace(hour=bh, minute=bm, second=0, microsecond=0)
        buckets[b_ts].append(bar)

    result: list[Bar] = []
    for ts in sorted(buckets):
        grp = buckets[ts]
        result.append(
            Bar(
                timestamp=ts,
                open=grp[0].open,
                high=max(b.high for b in grp),
                low=min(b.low for b in grp),
                close=grp[-1].close,
                volume=sum(b.volume for b in grp),
            )
        )
    return result


def resample_option_bars(bars: Iterable[OptionBar], minutes: int) -> list[OptionBar]:
    """Deterministically aggregate 1m option bars for one contract into N-minute bars."""
    ordered = sorted(bars, key=lambda b: b.timestamp)
    if minutes == 1:
        return ordered
    buckets: dict[datetime, list[OptionBar]] = defaultdict(list)
    for bar in ordered:
        mins_since_0915 = (bar.timestamp.hour * 60 + bar.timestamp.minute) - (9 * 60 + 15)
        if mins_since_0915 < 0:
            continue
        bucket_idx = mins_since_0915 // minutes
        bh, bm = divmod((9 * 60 + 15) + bucket_idx * minutes, 60)
        b_ts = bar.timestamp.replace(hour=bh, minute=bm, second=0, microsecond=0)
        buckets[b_ts].append(bar)

    result: list[OptionBar] = []
    for ts in sorted(buckets):
        grp = buckets[ts]
        first = grp[0]
        result.append(
            OptionBar(
                timestamp=ts,
                symbol=first.symbol,
                expiry=first.expiry,
                strike=first.strike,
                option_type=first.option_type,
                open=first.open,
                high=max(b.high for b in grp),
                low=min(b.low for b in grp),
                close=grp[-1].close,
                volume=sum(b.volume for b in grp),
                oi=grp[-1].oi,
            )
        )
    return result


class MarketDataStore(ABC):
    """Abstract interface decoupling Phase 3 strategies from broker/CSV storage."""

    @abstractmethod
    def get_trading_dates(self) -> list[date]:
        raise NotImplementedError

    @abstractmethod
    def get_daily_context(self, d: date) -> DailyContext:
        raise NotImplementedError

    @abstractmethod
    def get_spot_bars(self, d: date, timeframe: Literal["1m", "3m", "5m", "15m"]) -> list[Bar]:
        raise NotImplementedError

    @abstractmethod
    def resolve_expiry(self, d: date, min_dte: int = 0) -> Optional[date]:
        raise NotImplementedError

    @abstractmethod
    def get_option_bars(
        self,
        d: date,
        strike: int,
        option_type: OptionType,
        timeframe: Literal["1m", "3m", "5m", "15m"],
        expiry: Optional[date] = None,
    ) -> list[OptionBar]:
        raise NotImplementedError


class InMemoryMarketDataStore(MarketDataStore):
    """Unified in-memory market data container used by CSV loaders, broker adapters, and tests."""

    def __init__(
        self,
        spot_1m_by_date: dict[date, list[Bar]],
        spot_1d: list[Bar],
        vix_by_date: Optional[dict[date, float]] = None,
        lot_sizes_by_date: Optional[dict[date, int]] = None,
        preopen_0907_by_date: Optional[dict[date, Decimal]] = None,
        option_bars_by_date: Optional[dict[date, dict[tuple[date, int, OptionType], list[OptionBar]]]] = None,
        spot_tf_overrides: Optional[dict[tuple[date, str], list[Bar]]] = None,
        option_tf_overrides: Optional[dict[tuple[date, str, date, int, OptionType], list[OptionBar]]] = None,
    ):
        self._spot_1m = {d: sorted(bars, key=lambda b: b.timestamp) for d, bars in spot_1m_by_date.items()}
        self._spot_1d = sorted(spot_1d, key=lambda b: b.timestamp)
        self._vix = dict(vix_by_date or {})
        self._lot_sizes = dict(lot_sizes_by_date or {})
        self._preopen_0907 = dict(preopen_0907_by_date or {})
        self._option_1m = option_bars_by_date or {}
        self._spot_overrides = spot_tf_overrides or {}
        self._option_overrides = option_tf_overrides or {}

    def get_trading_dates(self) -> list[date]:
        dates = set(self._spot_1m.keys()) | {d for d, _ in self._spot_overrides.keys()}
        return sorted(dates)

    def get_daily_context(self, d: date) -> DailyContext:
        prior_1d = [b for b in self._spot_1d if b.timestamp.date() < d]
        prev_spot = prior_1d[-1] if prior_1d else None
        prior_yr_bars = [b for b in prior_1d if b.timestamp.year < d.year]
        prev_yr_close = prior_yr_bars[-1].close if prior_yr_bars else None

        prior_vix_dates = [vd for vd in self._vix if vd < d]
        vix_close = self._vix[max(prior_vix_dates)] if prior_vix_dates else None

        # Weekly base close: most recent prior Friday (weekday == 4) or 5 bars back
        weekly_bars = [b for b in prior_1d if b.timestamp.weekday() == 4]
        weekly_base_close = weekly_bars[-1].close if weekly_bars else (prev_spot.close if prev_spot else None)
        weekly_vix_dates = [vd for vd in self._vix if vd < d and vd.weekday() == 4]
        weekly_vix = self._vix[max(weekly_vix_dates)] if weekly_vix_dates else vix_close

        if d not in self._lot_sizes:
            raise ContractSpecMissingError(f"Lot size missing for {d}; cannot validate risk sizing.")

        return DailyContext(
            trade_date=d,
            prev_spot_bar=prev_spot,
            spot_1d_history=prior_1d,
            vix_close=vix_close,
            prev_yr_close=prev_yr_close,
            preopen_0907=self._preopen_0907.get(d),
            lot_size=self._lot_sizes[d],
            weekly_base_close=weekly_base_close,
            weekly_vix=weekly_vix,
            weekly_dte=5,
        )

    def get_spot_bars(self, d: date, timeframe: Literal["1m", "3m", "5m", "15m"]) -> list[Bar]:
        if (d, timeframe) in self._spot_overrides:
            return list(self._spot_overrides[(d, timeframe)])
        bars_1m = self._spot_1m.get(d, [])
        if not bars_1m:
            return []
        mins = int(timeframe.rstrip("m"))
        return resample_bars(bars_1m, mins)

    def resolve_expiry(self, d: date, min_dte: int = 0) -> Optional[date]:
        day_map = self._option_1m.get(d, {})
        expiries = sorted({exp for (exp, _, _) in day_map.keys() if (exp - d).days >= min_dte})
        if expiries:
            return expiries[0]
        override_exp = sorted(
            {
                exp
                for (od, _, exp, _, _) in self._option_overrides.keys()
                if od == d and (exp - d).days >= min_dte
            }
        )
        return override_exp[0] if override_exp else None

    def get_option_bars(
        self,
        d: date,
        strike: int,
        option_type: OptionType,
        timeframe: Literal["1m", "3m", "5m", "15m"],
        expiry: Optional[date] = None,
    ) -> list[OptionBar]:
        target_exp = expiry or self.resolve_expiry(d)
        if target_exp is None:
            return []
        if (d, timeframe, target_exp, strike, option_type) in self._option_overrides:
            return list(self._option_overrides[(d, timeframe, target_exp, strike, option_type)])
        bars_1m = self._option_1m.get(d, {}).get((target_exp, strike, option_type), [])
        if not bars_1m:
            return []
        mins = int(timeframe.rstrip("m"))
        return resample_option_bars(bars_1m, mins)


class CSVMarketDataStore(InMemoryMarketDataStore):
    """Loads Spot, VIX, Options, Lot Sizes, and 09:07 Pre-Open CSVs from a directory."""

    def __init__(self, data_dir: str | Path):
        root = Path(data_dir)
        if not root.exists():
            raise FileNotFoundError(f"Market data directory does not exist: {root}")

        spot_1m_by_date: dict[date, list[Bar]] = defaultdict(list)
        spot_1m_path = root / "spot_1m.csv"
        if spot_1m_path.exists():
            for row in self._read_csv(spot_1m_path):
                ts = _parse_datetime(row["timestamp"])
                spot_1m_by_date[ts.date()].append(
                    Bar(ts, float(row["open"]), float(row["high"]), float(row["low"]), float(row["close"]), float(row.get("volume", 0.0)))
                )

        spot_overrides: dict[tuple[date, str], list[Bar]] = defaultdict(list)
        for tf in ("5m", "15m"):
            p = root / f"spot_{tf}.csv"
            if p.exists():
                for row in self._read_csv(p):
                    ts = _parse_datetime(row["timestamp"])
                    spot_overrides[(ts.date(), tf)].append(
                        Bar(ts, float(row["open"]), float(row["high"]), float(row["low"]), float(row["close"]), float(row.get("volume", 0.0)))
                    )

        spot_1d: list[Bar] = []
        spot_1d_path = root / "spot_1d.csv"
        if spot_1d_path.exists():
            for row in self._read_csv(spot_1d_path):
                d = _parse_date(row["date"])
                ts = datetime.combine(d, datetime.min.time())
                spot_1d.append(
                    Bar(ts, float(row["open"]), float(row["high"]), float(row["low"]), float(row["close"]), float(row.get("volume", 0.0)))
                )

        vix_by_date: dict[date, float] = {}
        vix_path = root / "india_vix.csv"
        if vix_path.exists():
            for row in self._read_csv(vix_path):
                vix_by_date[_parse_date(row["date"])] = float(row["close"])

        lot_sizes: dict[date, int] = {}
        lot_path = root / "lot_sizes.csv"
        if lot_path.exists():
            for row in self._read_csv(lot_path):
                lot_sizes[_parse_date(row["date"])] = int(row["lot_size"])

        preopen_0907: dict[date, Decimal] = {}
        preopen_path = root / "preopen_0907.csv"
        if preopen_path.exists():
            for row in self._read_csv(preopen_path):
                preopen_0907[_parse_date(row["date"])] = Decimal(row["open"].strip())

        option_1m: dict[date, dict[tuple[date, int, OptionType], list[OptionBar]]] = defaultdict(lambda: defaultdict(list))
        opt_1m_path = root / "options_1m.csv"
        if opt_1m_path.exists():
            for row in self._read_csv(opt_1m_path):
                ts = _parse_datetime(row["timestamp"])
                exp = _parse_date(row["expiry"])
                strike = int(float(row["strike"]))
                otype: OptionType = "CE" if row["option_type"].strip().upper() == "CE" else "PE"
                option_1m[ts.date()][(exp, strike, otype)].append(
                    OptionBar(
                        ts,
                        row.get("symbol", f"NIFTY{exp:%y%m%d}{strike}{otype}"),
                        exp,
                        strike,
                        otype,
                        float(row["open"]),
                        float(row["high"]),
                        float(row["low"]),
                        float(row["close"]),
                        float(row.get("volume", 0.0)),
                        float(row.get("oi", 0.0)),
                    )
                )

        option_overrides: dict[tuple[date, str, date, int, OptionType], list[OptionBar]] = defaultdict(list)
        for tf in ("5m", "15m"):
            p = root / f"options_{tf}.csv"
            if p.exists():
                for row in self._read_csv(p):
                    ts = _parse_datetime(row["timestamp"])
                    exp = _parse_date(row["expiry"])
                    strike = int(float(row["strike"]))
                    otype = "CE" if row["option_type"].strip().upper() == "CE" else "PE"
                    option_overrides[(ts.date(), tf, exp, strike, otype)].append(
                        OptionBar(
                            ts,
                            row.get("symbol", f"NIFTY{exp:%y%m%d}{strike}{otype}"),
                            exp,
                            strike,
                            otype,
                            float(row["open"]),
                            float(row["high"]),
                            float(row["low"]),
                            float(row["close"]),
                            float(row.get("volume", 0.0)),
                            float(row.get("oi", 0.0)),
                        )
                    )

        super().__init__(
            spot_1m_by_date=dict(spot_1m_by_date),
            spot_1d=spot_1d,
            vix_by_date=vix_by_date,
            lot_sizes_by_date=lot_sizes,
            preopen_0907_by_date=preopen_0907,
            option_bars_by_date=dict(option_1m),
            spot_tf_overrides=dict(spot_overrides),
            option_tf_overrides=dict(option_overrides),
        )

    @staticmethod
    def _read_csv(path: Path) -> list[dict[str, str]]:
        with path.open("r", newline="", encoding="utf-8") as fh:
            return list(csv.DictReader(fh))
