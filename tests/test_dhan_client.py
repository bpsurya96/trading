"""Offline mocked unit tests for DhanHQ v2 Data API client and CSV downloader."""

from __future__ import annotations

import os
import tempfile
import unittest
from datetime import date, datetime
from pathlib import Path
from unittest.mock import patch

from backtester.data_loader import CSVMarketDataStore
from backtester.dhan_client import (
    DhanAPIError,
    DhanConfig,
    DhanDataClient,
    IST,
    save_dhan_dataset,
)


class _FakeResponse:
    def __init__(self, status_code: int, payload: dict, text: str = ""):
        self.status_code = status_code
        self._payload = payload
        self.text = text or str(payload)

    def json(self) -> dict:
        return self._payload


class _FakeSession:
    def __init__(self, handler):
        self.handler = handler
        self.calls: list[tuple[str, dict, dict]] = []

    def post(self, url, headers=None, json=None, timeout=None):
        self.calls.append((url, headers or {}, json or {}))
        return self.handler(url, headers or {}, json or {})


def _epoch_ist(y: int, m: int, d: int, hh: int, mm: int) -> int:
    return int(datetime(y, m, d, hh, mm, tzinfo=IST).timestamp())


class TestDhanClient(unittest.TestCase):
    def test_config_from_env_file_and_missing_token_guard(self):
        with tempfile.TemporaryDirectory() as tmp:
            env_file = Path(tmp) / ".env"
            env_file.write_text('DHAN_CLIENT_ID="100001"\nDHAN_ACCESS_TOKEN="jwt-secret"\n', encoding="utf-8")
            with patch.dict(os.environ, {}, clear=True):
                cfg = DhanConfig.from_env(env_file)
                self.assertEqual(cfg.client_id, "100001")
                self.assertEqual(cfg.access_token, "jwt-secret")

                empty_env = Path(tmp) / ".empty.env"
                empty_env.write_text("# empty\n", encoding="utf-8")
                with self.assertRaises(ValueError):
                    DhanConfig.from_env(empty_env)

    def test_intraday_90_day_chunking_and_429_retry_backoff(self):
        attempt_counter = {"n": 0}
        sleeps: list[float] = []
        now = {"t": 100.0}

        def fake_sleep(sec: float) -> None:
            sleeps.append(sec)
            now["t"] += sec

        def handler(url, headers, payload):
            attempt_counter["n"] += 1
            self.assertEqual(headers["access-token"], "tok")
            self.assertEqual(headers["client-id"], "cid")
            if attempt_counter["n"] == 1:
                return _FakeResponse(429, {"errorCode": "RL001"}, "rate limit")
            ts = _epoch_ist(2026, 7, 15, 9, 15) if "2026-07" in payload["fromDate"] else _epoch_ist(2026, 10, 15, 9, 15)
            return _FakeResponse(
                200,
                {
                    "open": [24100.0],
                    "high": [24120.0],
                    "low": [24090.0],
                    "close": [24110.0],
                    "volume": [100],
                    "timestamp": [ts],
                },
            )

        sess = _FakeSession(handler)
        client = DhanDataClient(
            DhanConfig(client_id="cid", access_token="tok", min_request_interval_sec=0.25),
            session=sess,  # type: ignore[arg-type]
            sleep_fn=fake_sleep,
            monotonic_fn=lambda: now["t"],
        )
        # 120-day range forces 2 intraday chunks (<=85d each); 1st call fails 429 -> total 3 POSTs
        bars = client.fetch_intraday_ohlc("13", date(2026, 7, 1), date(2026, 10, 28), interval="1")
        self.assertEqual(len(sess.calls), 3)
        self.assertEqual(len(bars), 2)
        self.assertIn(0.6, sleeps)  # backoff from attempt 0
        self.assertEqual(bars[0].timestamp, datetime(2026, 7, 15, 9, 15))

    def test_401_raises_clean_api_error(self):
        sess = _FakeSession(lambda u, h, p: _FakeResponse(401, {}, "Unauthorized"))
        client = DhanDataClient(
            DhanConfig(client_id="cid", access_token="bad", min_request_interval_sec=0.0),
            session=sess,  # type: ignore[arg-type]
            sleep_fn=lambda _: None,
        )
        with self.assertRaises(DhanAPIError):
            client.fetch_daily_ohlc("13", date(2026, 7, 1), date(2026, 7, 10))

    def test_rolling_option_fixed_strike_stitching_and_csv_roundtrip(self):
        d = date(2026, 7, 15)
        exp = date(2026, 7, 16)
        t1 = _epoch_ist(2026, 7, 15, 9, 15)
        t2 = _epoch_ist(2026, 7, 15, 9, 16)

        def handler(url, headers, payload):
            if url.endswith("charts/historical"):
                ep = _epoch_ist(2026, 7, 14, 9, 15)
                val = 12.5 if payload["securityId"] == "21" else 24100.0
                return _FakeResponse(
                    200,
                    {"open": [val], "high": [val + 20], "low": [val - 10], "close": [val], "volume": [0], "timestamp": [ep]},
                )
            if url.endswith("charts/intraday"):
                return _FakeResponse(
                    200,
                    {
                        "open": [24100.0, 24150.0],
                        "high": [24120.0, 24170.0],
                        "low": [24090.0, 24140.0],
                        "close": [24115.0, 24165.0],
                        "volume": [100, 120],
                        "timestamp": [t1, t2],
                    },
                )
            # Rolling options: Spot moves from 24100 -> 24150 between 09:15 and 09:16
            # "ATM" shifts from 24100 -> 24150, while "ATM-1" captures 24100 at 09:16!
            # Stitching across offsets preserves continuous bars for fixed strike 24100!
            leg_key = "ce" if payload["drvOptionType"] == "CALL" else "pe"
            if payload["strike"] == "ATM":
                strikes = [24100, 24150]
            elif payload["strike"] == "ATM-1":
                strikes = [24050, 24100]
            else:
                strikes = [24150, 24200]
            return _FakeResponse(
                200,
                {
                    "data": {
                        leg_key: {
                            "open": [100.0, 110.0],
                            "high": [105.0, 118.0],
                            "low": [98.0, 108.0],
                            "close": [103.0, 115.0],
                            "volume": [5000, 6000],
                            "oi": [100000, 102000],
                            "iv": [13.0, 13.1],
                            "spot": [24115.0, 24165.0],
                            "strike": strikes,
                            "timestamp": [t1, t2],
                        }
                    }
                },
            )

        sess = _FakeSession(handler)
        client = DhanDataClient(
            DhanConfig(client_id="cid", access_token="tok", min_request_interval_sec=0.0),
            session=sess,  # type: ignore[arg-type]
            sleep_fn=lambda _: None,
        )
        with tempfile.TemporaryDirectory() as tmp:
            stats = save_dhan_dataset(
                client=client,
                out_dir=tmp,
                start_date=d,
                end_date=d,
                expiry_map={d: exp},
                strike_offsets=("ATM-1", "ATM", "ATM+1"),
                option_interval="1",
                lot_sizes_by_date={d: 65},
            )
            self.assertEqual(stats["trading_days"], 1)
            store = CSVMarketDataStore(tmp)
            # Fixed strike 24100 CE must have BOTH 09:15 and 09:16 bars seamlessly stitched!
            bars_24100_ce = store.get_option_bars(d, 24100, "CE", "1m", expiry=exp)
            self.assertEqual(len(bars_24100_ce), 2)
            self.assertEqual(bars_24100_ce[0].timestamp, datetime(2026, 7, 15, 9, 15))
            self.assertEqual(bars_24100_ce[1].timestamp, datetime(2026, 7, 15, 9, 16))


if __name__ == "__main__":
    unittest.main()
