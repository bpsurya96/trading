# Phase 3 Research Backtester (`backtester/`)

Modular, deterministic **historical validation engine** for the Phase 2 shortlisted Nifty intraday CE/PE buying configurations (`Configs 1–4` + `S-31` / `S-36` filter toggles) across **₹50,000** and **₹1,00,000** capital profiles side-by-side.

> **Important:** Strictly an offline research simulator. Contains zero broker API connections, zero live order placement, and zero fabricated historical market data.

## Downloading Historical Data via DhanHQ v2 (`Data API`)

1. Copy `.env.example` to `.env` (`.env` and `data/` are ignored by `.gitignore`) and fill in your Dhan Data API credentials:
   ```bash
   cp .env.example .env
   ```
   Requires an active Dhan Data API subscription (`DHAN_CLIENT_ID` and `DHAN_ACCESS_TOKEN`).
2. Fetch Nifty Spot (`1D`, `1m`), `INDIAVIX`, and expired rolling options (`ATM-2..ATM+2` across `CALL`/`PUT`, automatically stitched by fixed strike across intraday moves):
   ```bash
   .venv/bin/python -m backtester.fetch_dhan \
     --start 2026-06-01 \
     --end 2026-07-31 \
     --out-dir ./data/nifty_dhan \
     --lot-sizes-csv ./lot_sizes.csv \
     --expiry-csv ./expiry_calendar.csv
   ```
   *(Pass `--lot-sizes-csv` and `--expiry-csv` for exact historical NSE lot sizes and holiday-adjusted weekly expiry dates.)*

## Expected Local CSV Schema (`--data-dir`)

Place broker-exported or vendor historical files in a local folder (gitignored if added to `data/`):

- `spot_1d.csv`: `date,open,high,low,close,volume` (`YYYY-MM-DD`)
- `spot_1m.csv` *(or `spot_5m.csv`, `spot_15m.csv`)*: `timestamp,open,high,low,close,volume` (`YYYY-MM-DD HH:MM:SS`, IST bar-open timestamps starting `09:15:00`)
- `india_vix.csv`: `date,close`
- `lot_sizes.csv`: `date,lot_size` *(required for every simulated trading date; e.g., `65`, `75`, `50`, `25`)*
- `options_1m.csv` *(or `options_5m.csv`, `options_15m.csv`)*: `timestamp,symbol,expiry,strike,option_type,open,high,low,close,volume,oi`
- `preopen_0907.csv` *(required for `config4` `S-47a`)*: `date,open`

## CLI Usage

```bash
.venv/bin/python -m backtester.cli \
  --data-dir ./data/nifty \
  --strategy config1 \
  --use-s31
```

Available `--strategy` options:
- `config1`: `S-12` POB Intraday (Spot -> ATM CE/PE)
- `config1b`: `S-12` POB Intraday + Option Opening High Confirmation
- `config2`: `S-37` Intraday Square Numbers (`n^2` + 3-step midpoint closing SL)
- `config3`: `S-08` Gap-Up/Gap-Down (`O=H`/`O=L` + Inside Bar / `30m <= 150pt`, Buying Only)
- `config4`: `S-47a` Combo Timing Candle (requires `preopen_0907.csv` unless `--allow-0915-mod` is passed)

## Run Verification Tests

```bash
.venv/bin/python -m unittest discover -s tests -v
```
