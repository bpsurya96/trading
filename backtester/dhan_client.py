"""Read-only DhanHQ v2 Historical & Rolling Options Data API client.

Strictly restricted to market-data endpoints (/v2/charts/*). Zero order/trading endpoints.
Verified against DhanHQ v2 documentation:
- POST /v2/charts/historical  (Daily OHLC back to inception)
- POST /v2/charts/intraday    (1m/5m/15m/25m/60m OHLC, <= 90 days/request, <= 5 years)
- POST /v2/charts/rollingoption (Expired rolling options OHLC/IV/OI/Strike, 1 day/request)
Rate limit: 5 req/sec on Data APIs (RL001 / HTTP 429).
"""

from __future__ import annotations

import csv
import os
import time
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any, Callable, Iterable, Literal, Optional
from zoneinfo import ZoneInfo

import requests

from backtester.models import Bar, OptionBar, OptionType


IST = ZoneInfo("Asia/Kolkata")
DHAN_BASE_URL = "https://api.dhan.co/v2"
NIFTY_SECURITY_ID = "13"
INDIAVIX_SECURITY_ID = "21"


class DhanAPIError(RuntimeError):
    """Raised when DhanHQ v2 Data API returns an unexpected HTTP or payload error."""


@dataclass(frozen=True)
class DhanConfig:
    """Dhan Data API credentials loaded from environment variables or .env."""

    client_id: str
    access_token: str
    base_url: str = DHAN_BASE_URL
    min_request_interval_sec: float = 0.25  # <= 4 req/s (safely below Dhan 5 req/s cap)
    max_retries: int = 4
    timeout_sec: float = 30.0

    @classmethod
    def from_env(cls, env_path: str | Path = ".env") -> "DhanConfig":
        """Load credentials from OS env first, falling back to an untracked .env file."""
        file_vars: dict[str, str] = {}
        p = Path(env_path)
        if p.exists():
            for line in p.read_text(encoding="utf-8").splitlines():
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                k, v = line.split("=", 1)
                file_vars[k.strip()] = v.strip().strip('"').strip("'")

        client_id = os.environ.get("DHAN_CLIENT_ID") or file_vars.get("DHAN_CLIENT_ID", "")
        access_token = os.environ.get("DHAN_ACCESS_TOKEN") or file_vars.get("DHAN_ACCESS_TOKEN", "")
        if not access_token:
            raise ValueError(
                "Missing DHAN_ACCESS_TOKEN. Set DHAN_ACCESS_TOKEN in your environment or local .env file."
            )
        return cls(client_id=client_id, access_token=access_token)


def _epoch_to_ist_naive(epoch_val: int | float) -> datetime:
    """Convert Dhan epoch seconds into naive IST datetime aligned to pipeline convention."""
    return datetime.fromtimestamp(float(epoch_val), tz=IST).replace(tzinfo=None)


def _date_chunks(start_date: date, end_date: date, max_days: int) -> list[tuple[date, date]]:
    if end_date < start_date:
        raise ValueError(f"end_date ({end_date}) < start_date ({start_date})")
    chunks: list[tuple[date, date]] = []
    cur = start_date
    while cur <= end_date:
        chunk_end = min(end_date, cur + timedelta(days=max_days - 1))
        chunks.append((cur, chunk_end))
        cur = chunk_end + timedelta(days=1)
    return chunks


class DhanDataClient:
    """Rate-limited HTTPS client for DhanHQ v2 Historical & Rolling Options APIs."""

    def __init__(
        self,
        config: DhanConfig,
        session: Optional[requests.Session] = None,
        sleep_fn: Callable[[float], None] = time.sleep,
        monotonic_fn: Callable[[], float] = time.monotonic,
    ):
        self.config = config
        self.session = session or requests.Session()
        self._sleep = sleep_fn
        self._monotonic = monotonic_fn
        self._last_request_ts = 0.0

    def _headers(self) -> dict[str, str]:
        hdrs = {
            "Content-Type": "application/json",
            "Accept": "application/json",
            "access-token": self.config.access_token,
        }
        if self.config.client_id:
            hdrs["client-id"] = self.config.client_id
        return hdrs

    def _post(self, endpoint: str, payload: dict[str, Any]) -> dict[str, Any]:
        url = f"{self.config.base_url.rstrip('/')}/{endpoint.lstrip('/')}"
        for attempt in range(self.config.max_retries + 1):
            elapsed = self._monotonic() - self._last_request_ts
            wait_needed = self.config.min_request_interval_sec - elapsed
            if wait_needed > 0:
                self._sleep(wait_needed)

            self._last_request_ts = self._monotonic()
            resp = self.session.post(
                url,
                headers=self._headers(),
                json=payload,
                timeout=self.config.timeout_sec,
            )
            if resp.status_code == 200:
                return resp.json()
            if resp.status_code in (429, 500, 502, 503, 504) and attempt < self.config.max_retries:
                backoff = min(8.0, (2 ** attempt) * 0.6)
                self._sleep(backoff)
                continue
            raise DhanAPIError(f"Dhan API {endpoint} failed ({resp.status_code}): {resp.text[:300]}")
        raise DhanAPIError(f"Dhan API {endpoint} exhausted retries")

    @staticmethod
    def _parse_chart_arrays(data: dict[str, Any]) -> list[Bar]:
        opens = data.get("open") or []
        highs = data.get("high") or []
        lows = data.get("low") or []
        closes = data.get("close") or []
        vols = data.get("volume") or [0.0] * len(closes)
        timestamps = data.get("timestamp") or []
        bars: list[Bar] = []
        for idx in range(min(len(timestamps), len(opens), len(highs), len(lows), len(closes))):
            bars.append(
                Bar(
                    timestamp=_epoch_to_ist_naive(timestamps[idx]),
                    open=float(opens[idx]),
                    high=float(highs[idx]),
                    low=float(lows[idx]),
                    close=float(closes[idx]),
                    volume=float(vols[idx]) if idx < len(vols) else 0.0,
                )
            )
        return bars

    def fetch_daily_ohlc(
        self,
        security_id: str,
        start_date: date,
        end_date: date,
        exchange_segment: str = "IDX_I",
        instrument: str = "INDEX",
        oi: bool = False,
    ) -> list[Bar]:
        """Fetch Daily OHLC via POST /v2/charts/historical."""
        payload = {
            "securityId": security_id,
            "exchangeSegment": exchange_segment,
            "instrument": instrument,
            "oi": oi,
            "fromDate": start_date.isoformat(),
            "toDate": end_date.isoformat(),
        }
        data = self._post("charts/historical", payload)
        bars = self._parse_chart_arrays(data)
        dedup = {b.timestamp.date(): b for b in bars}
        return [dedup[k] for k in sorted(dedup)]

    def fetch_intraday_ohlc(
        self,
        security_id: str,
        start_date: date,
        end_date: date,
        interval: Literal["1", "5", "15", "25", "60"] = "1",
        exchange_segment: str = "IDX_I",
        instrument: str = "INDEX",
        oi: bool = False,
        chunk_days: int = 85,
    ) -> list[Bar]:
        """Fetch intraday bars via POST /v2/charts/intraday, safely chunked <= 90 days."""
        all_bars: dict[datetime, Bar] = {}
        for c_start, c_end in _date_chunks(start_date, end_date, max_days=min(90, chunk_days)):
            payload = {
                "securityId": security_id,
                "exchangeSegment": exchange_segment,
                "instrument": instrument,
                "interval": interval,
                "oi": "true" if oi else "false",
                "fromDate": c_start.isoformat(),
                "toDate": c_end.isoformat(),
            }
            data = self._post("charts/intraday", payload)
            for bar in self._parse_chart_arrays(data):
                all_bars[bar.timestamp] = bar
        return [all_bars[ts] for ts in sorted(all_bars)]

    def fetch_rolling_option_day(
        self,
        trade_date: date,
        strike_offset: str,
        option_type: OptionType,
        expiry_date: date,
        interval: Literal["1", "5", "15", "25", "60"] = "1",
        expiry_flag: Literal["WEEK", "MONTH"] = "WEEK",
        expiry_code: int = 1,
        security_id: int = 13,
    ) -> list[OptionBar]:
        """Fetch 1 trading day of expired rolling option OHLC via POST /v2/charts/rollingoption."""
        drv_type = "CALL" if option_type == "CE" else "PUT"
        leg_key = "ce" if option_type == "CE" else "pe"
        payload = {
            "exchangeSegment": "NSE_FNO",
            "interval": interval,
            "securityId": security_id,
            "instrument": "OPTIDX",
            "expiryFlag": expiry_flag,
            "expiryCode": expiry_code,
            "strike": strike_offset,
            "drvOptionType": drv_type,
            "requiredData": ["open", "high", "low", "close", "volume", "iv", "oi", "spot", "strike"],
            "fromDate": trade_date.isoformat(),
            "toDate": trade_date.isoformat(),
        }
        raw = self._post("charts/rollingoption", payload)
        container = raw.get("data") if isinstance(raw.get("data"), dict) else raw
        leg = container.get(leg_key) or {}

        timestamps = leg.get("timestamp") or []
        opens = leg.get("open") or []
        highs = leg.get("high") or []
        lows = leg.get("low") or []
        closes = leg.get("close") or []
        vols = leg.get("volume") or [0.0] * len(closes)
        ois = leg.get("oi") or [0.0] * len(closes)
        strikes = leg.get("strike") or []

        bars: list[OptionBar] = []
        n = min(len(timestamps), len(opens), len(highs), len(lows), len(closes), len(strikes))
        for idx in range(n):
            ts = _epoch_to_ist_naive(timestamps[idx])
            strike_val = int(round(float(strikes[idx])))
            bars.append(
                OptionBar(
                    timestamp=ts,
                    symbol=f"NIFTY{expiry_date:%y%m%d}{strike_val}{option_type}",
                    expiry=expiry_date,
                    strike=strike_val,
                    option_type=option_type,
                    open=float(opens[idx]),
                    high=float(highs[idx]),
                    low=float(lows[idx]),
                    close=float(closes[idx]),
                    volume=float(vols[idx]) if idx < len(vols) else 0.0,
                    oi=float(ois[idx]) if idx < len(ois) else 0.0,
                )
            )
        return bars


def save_dhan_dataset(
    client: DhanDataClient,
    out_dir: str | Path,
    start_date: date,
    end_date: date,
    expiry_map: dict[date, date],
    strike_offsets: Iterable[str] = ("ATM-2", "ATM-1", "ATM", "ATM+1", "ATM+2"),
    option_interval: Literal["1", "5", "15"] = "1",
    lot_sizes_by_date: Optional[dict[date, int]] = None,
) -> dict[str, int]:
    """Download Spot 1D/1m, VIX 1D, and fixed-strike-stitched Rolling Options into CSVMarketDataStore format."""
    root = Path(out_dir)
    root.mkdir(parents=True, exist_ok=True)

    spot_1d = client.fetch_daily_ohlc(NIFTY_SECURITY_ID, start_date - timedelta(days=400), end_date)
    vix_1d = client.fetch_daily_ohlc(INDIAVIX_SECURITY_ID, start_date - timedelta(days=30), end_date)
    spot_1m = client.fetch_intraday_ohlc(NIFTY_SECURITY_ID, start_date, end_date, interval="1")

    _write_daily_csv(root / "spot_1d.csv", spot_1d)
    _write_vix_csv(root / "india_vix.csv", vix_1d)
    _write_intraday_csv(root / "spot_1m.csv", spot_1m)

    trading_days = sorted({b.timestamp.date() for b in spot_1m})
    if lot_sizes_by_date:
        _write_lot_sizes_csv(root / "lot_sizes.csv", trading_days, lot_sizes_by_date)

    # Deduplicate by (timestamp, expiry, strike, option_type) across ATM-k..ATM+k offsets
    # so each fixed strike keeps continuous intraday coverage even when Spot shifts strikes.
    stitched_opts: dict[tuple[datetime, date, int, OptionType], OptionBar] = {}
    for d in trading_days:
        exp = expiry_map.get(d, d)
        for offset in strike_offsets:
            for otype in ("CE", "PE"):
                day_bars = client.fetch_rolling_option_day(
                    trade_date=d,
                    strike_offset=offset,
                    option_type=otype,  # type: ignore[arg-type]
                    expiry_date=exp,
                    interval=option_interval,
                )
                for ob in day_bars:
                    stitched_opts[(ob.timestamp, ob.expiry, ob.strike, ob.option_type)] = ob

    opt_list = [stitched_opts[k] for k in sorted(stitched_opts)]
    opt_filename = f"options_{option_interval}m.csv"
    _write_options_csv(root / opt_filename, opt_list)

    return {
        "spot_1d_bars": len(spot_1d),
        "vix_1d_bars": len(vix_1d),
        "spot_1m_bars": len(spot_1m),
        "option_bars": len(opt_list),
        "trading_days": len(trading_days),
    }


def _write_daily_csv(path: Path, bars: list[Bar]) -> None:
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["date", "open", "high", "low", "close", "volume"])
        for b in bars:
            w.writerow([b.timestamp.date().isoformat(), b.open, b.high, b.low, b.close, b.volume])


def _write_vix_csv(path: Path, bars: list[Bar]) -> None:
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["date", "close"])
        for b in bars:
            w.writerow([b.timestamp.date().isoformat(), b.close])


def _write_intraday_csv(path: Path, bars: list[Bar]) -> None:
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["timestamp", "open", "high", "low", "close", "volume"])
        for b in bars:
            w.writerow([b.timestamp.strftime("%Y-%m-%d %H:%M:%S"), b.open, b.high, b.low, b.close, b.volume])


def _write_options_csv(path: Path, bars: list[OptionBar]) -> None:
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["timestamp", "symbol", "expiry", "strike", "option_type", "open", "high", "low", "close", "volume", "oi"])
        for b in bars:
            w.writerow([
                b.timestamp.strftime("%Y-%m-%d %H:%M:%S"),
                b.symbol,
                b.expiry.isoformat(),
                b.strike,
                b.option_type,
                b.open,
                b.high,
                b.low,
                b.close,
                b.volume,
                b.oi,
            ])


def _write_lot_sizes_csv(path: Path, days: list[date], lot_map: dict[date, int]) -> None:
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["date", "lot_size"])
        for d in days:
            if d in lot_map:
                w.writerow([d.isoformat(), lot_map[d]])
