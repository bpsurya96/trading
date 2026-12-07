# Knowledge Gaps, Proprietary Dependencies & Verification Ledger

All items below are explicitly flagged **`REQUIRES MANUAL VERIFICATION`** because the source lectures withhold proprietary formulas, omit prerequisite videos/Excel sheets, contain un-transcribed stretches, or exhibit numeric/verbal inconsistencies across recordings. **Per quality rules, no numbers or missing logic were guessed or invented.**

---

## 1. Missing Source Files & Prerequisite Lectures

| Item | Referenced In | Impact on Understanding / Automation | Status |
|------|---------------|--------------------------------------|--------|
| **Session 1 (Master Stroke / Fortune Signals v3 setup)** | `Session_2.mp4` (`00:57:38`), `session_5_POB` (`00:08:23`) | Baseline setup of `Fortune Signals v3` & early overview missing from `lecture_videos/`. | `REQUIRES MANUAL VERIFICATION` |
| **Session 3 (God & Guru Original Lesson)** | `session_4.mp4` (`00:23:33`, `01:21:00–01:42:25`) | Core rules for `God (09:15 1m)` & `Guru (11:39 1m)` had to be reconstructed from `session_4` Q&A recap; full `Guru` range cap & SL variants need confirmation. | `REQUIRES MANUAL VERIFICATION` |
| **`TIME CYCLE EXCEL SHEET 2 (1).xlsx`** | `session_8_FOREX.mp4` (`01:02:00–02:15:11`) | Tabs `static dates` (below Apr 6), `360` degree table, `GANN DATES` spiral (complete), `ALL ANNIVERSARY`, `FO ANNIVERSARY STOCK`, `Moving Averages` unseen in full. | `REQUIRES MANUAL VERIFICATION` |
| **`Astro dates for 2026.xlsx`** | `session_10_Astro.mp4` (`00:04:00–01:11:44`) | Tabs `inference`, `2025`, `2024`, `2023`, `Sheet1`, and full `2026` ingress/aspect tables not saved in `lecture_videos/`. | `REQUIRES MANUAL VERIFICATION` |
| **Standalone Referenced Videos (`Advanced Cyclic Line`, `Pitchfork`)** | `Session_11_Combo.mp4` (`00:37:17`, `00:43:08`, `00:47:25`) | Exact 3-point cyclic construction (`NIFTY 369` & `Gold 2008`) and Pitchfork strategy deferred/missing. | `REQUIRES MANUAL VERIFICATION` |

---

## 2. Proprietary Indicators & Explicitly Withheld Formulas

| Proprietary Component | Mentioned In | What Is Known | What Is Hidden / Undisclosed |
|-----------------------|--------------|---------------|------------------------------|
| **`Fortune Signals v3` & `V6` (`FS`, `G-Buy`/`G-Sell`, `B-MGC`/`S-MGC`, `R-MGC`, `331 Magical Buy`, `FSB`, `Blue Line`, `Get Targets`)** | `Session_2`, `session_4`, `session_5`, `Session_6`, `session_8`, `Session_9`, `session_10`, `Session_11` | Parameter input boxes partially visible (`20,069 20,039 20,693 20,369 44,444 44,444 false 0900-0930`); `FS` genuine-close & blue-line execution rules clear. | Internal TradingView invite-only Pine Script equations computing signals, bands, and `MGC` triggers. `REQUIRES MANUAL VERIFICATION` |
| **`1Hr TPS 2` Indicator & `fortuneadvisorz.com/calculator` (`1Hr TPS` Tab)** | `Session_6_1hr_TPS.mp4` (`00:15:42–01:15:20`), `Session_10` (`00:01:54`) | Takes two `ZigZag++` timestamps `(Previous, Latest)` on `1h RTH` -> outputs `Timing Candle` & `S/R Candle`. | Exact mathematical time-price-square transformation from `(T1, T2)` to projected candle timestamps. `REQUIRES MANUAL VERIFICATION` |
| **Static Monthly `ONM & Decider` Indicator / Sheet** | `session_4.mp4` (`01:53:52`, `02:05:20`, `02:15:26`), `ONM & DECIDER FOR AUG 2026.xlsx` | Distinct from raw open price (`ONM`) and `POB` (`±0.146R`/`±0.236R`); values listed per stock in Aug 2026 `.xlsx`. | Numeric formula generating monthly stock `ONM`/`Decider` explicitly withheld (`"this number i will not teach"`). `REQUIRES MANUAL VERIFICATION` |
| **Prior-Evening `Advanced Gann` Window (`Slide 12`)** | `Session_11_Combo.mp4` (`00:30:36–00:32:28`, `frame_040`) | Evening-before 5m window (e.g., `NIFTY 1:20–1:25`, `BNF 12:05–12:10`) combined with `09:07` open for `Mega Combo`. | Formula explicitly withheld (`"even if you give me 1 lakh also, I will not teach"`). `REQUIRES MANUAL VERIFICATION` |
| **"Five Imp Numbers" (Remaining 4 Bases)** | `session_9_option_part2.mp4` (`01:10:42`) | `432`-multiples (origin `144`, `72`, `288`) and `729` are disclosed and graphed (`frame_048`). | Remaining 4 base numbers of the "5 Imp Numbers" not enumerated. `REQUIRES MANUAL VERIFICATION` |
| **Advanced Gann Macro Numbers & `2027` Forecast** | `session_9_option_part2.mp4` (`01:46:54`), `Session_8` | Claims `22,095 -> 36,163` by `21 Dec 2027` and mentions `67/69, 87, 108` / Gold `8,460`. | Underlying Gann projection formula withheld for advanced courses. `REQUIRES MANUAL VERIFICATION` |

---

## 3. Unresolved Cross-Video Contradictions & Discrepancies

1. **Spot ("Mother") vs. Option Chart ("Baby") Rule:** `session_5` (`01:08:08`) & `Session_2` (`01:21:45`) prohibit POB/signal tracking on decaying options, whereas `Session_6`, `Session_9 Part 1/2`, and `Session_10` run `1Hr TPS`, `(3n)^2`, and `n^2` directly on Option charts with Spot cross-check.
2. **Weekly Positional Option SL (`S-34`):** `session_9_option_part2` (`00:01:58` & `Session_10 01:29:12`) says prior full yellow square (`144` under `225`), while `00:27:19` uses `(225+144)/2 = 184.5` midpoint.
3. **Strike Selection Divisor & Labels (`S-32`):** Live screen (`frame_007`, `Session_9 p1`) shows `AGGRESSIVE`/`CONSERVATIVE`; audio (`part2 00:42:20`) states `/2, /5`; saved `VOLATALITY CALCULATOR` `.xlsx` shows `MEDIAM`/`HERO ZERO` + Weekly (`/2, /10, /2, /2`) vs. Monthly (`/2, /10, /2`) row swap + Dixon `/2, /2, /5`. Also `VOLATALITY CALCULATOR` `DEGREE GANN` tab contains **`#REF!`** errors from row 38 onward, and `VOLATATLITY CAL` uses `365` days vs. `range_calc_scripts` `diy = 360` (`+` `"FINNIFTY"` label copy-paste on `MIDCP`/`SENSEX`).
4. **Custom MAs & Cyclic Bar Discrepancies (`session_8_FOREX`):** Speaker says higher-TF `183` & `50` MAs sum to `9` (`183+50=233`), student references `90 MA` / `1, 3, 5` alongside `36/16/135`, and `72`nd 1m bar is spoken `"930"` while mathematically falling at `10:27` IST.
5. **EOD Cutoff Time:** `Session_2`, `4`, `5` (`POB_6.png`), `9 p2`, `11` specify **`15:15`** IST, whereas `session_8_FOREX` (`02:41:54`) mentions `"3:30 or 3:50"` in NSE God/Guru Q&A.
6. **`15s` vs `15m` Jackpot Conflict (`session_5_POB`):** Slide `POB_1.png` & `frame_025`/`frame_028` show **`15s`**, while audio at `00:46:22` & `00:49:48` says `"15 minutes"`.
7. **Wick Tolerance in `O=H`/`O=L`:** `session_4` (`01:00:43`) demands zero wick; `Session_6` (`00:11:52`) allows `1–2` pts in Index while rejecting `₹10`/`₹17`.
8. **Astro Planetary Days vs. Trading Bars & `Mercury R` Slip (`session_10_Astro`):** Audio says `"88 days"` / `"84 days"`, while `frame_015` (`88 bars, 128d`) & `frame_023` (`-84 bars, -588d`) use **trading bars**; `Basic` sheet lists Jupiter `DAYS = 144` (actual `11.86 yrs`); Mercury Retrograde stated bearish at `01:00:40` vs. spoken bullish at `01:15:13`.
9. **Combo Sheet Row Bug (`Session_11_Combo` `frame_009`):** Live screen `AMBER 67263` shows sum `33` instead of `24` (saved `intraday timing cabdle for members.xlsx` fixes formulas via `=SUM(MID(...))`).
10. **Panchak Explicit SL (`session_10_Astro` `01:06:44`):** Entry close beyond 5-day H/L and exact Fib targets (`1.000..2.618`) verified from `frame_051`, but SL rule omitted.

---

## 4. Transcription Gaps & Low-Confidence Audio Regions

- **`Session_9_options_part1.mp4` (`01:30:25–01:35:45` & `01:37:10–01:39:24`):** ~`5m 20s` un-transcribed stretch around `"TIME TRADING"` slide (`frame_048`) and ~`2m 14s` around `BANKNIFTY`, plus 3 Hindi ASR garble lines at `5770–5785s` (`01:36:10`). **`REQUIRES MANUAL VERIFICATION` via direct video playback.**
- **`Session_2.mp4` (`00:00:00–00:05:20` & `01:06:46–01:08:29`):** Initial `5m 20s` silent intro (no speech) and brief Tamil clip around `01:06:46` (`2734.0s` ASR garble).
- **ASR Number Corrections Verified Against Frames/Math:** `Session_9 p2`: `"Rs.80"` SL on `₹3` Coma = **`₹0.80`**; `Session_10`: `"Addis to species"` = **Aquarius to Pisces**, `"196 + 69 / 2"` = **`(196 + 169)/2`**; `Session_11`: `"750,000 points"` = **`750 to 1,000 points`**. Uncorrected unclear numbers in `session_7` June 1st Gold (`4,523–4,524` spoken vs `4,063` `frame_049`) remain flagged **`REQUIRES MANUAL VERIFICATION`**.
