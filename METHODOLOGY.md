# Methodology

Living document. Update it whenever a definition, assumption or source changes.

## 1. Scope
- Instrument: WTI crude oil futures (NYMEX, ticker CL).
- Period: 2011-08-03 to present. This is the first WPSR release date that can be verified from EIA's archive, so every signal has a verified release time. All three approaches use the same dates. Earlier data is warm-up only (stocks from 2005, futures from 2010-06-07; seasonal norms, moving averages) and is never used for results.
- Frequency: weekly master dataset (EIA fundamentals are weekly; futures are daily and aggregated or sampled to the weekly timeline; OPEC is monthly).

## 2. Timing and look-ahead rules
- EIA WPSR covers the week ending Friday and is released the following **Wednesday 10:30 ET** (delayed after US holidays).
- Each row stores `reference_date` (week ending) and `release_date`. Signals are tradable only from `release_date`.
- OPEC production (monthly, published in the MOMR roughly mid-month for the prior month) is lagged to its publication date, then forward-filled.
- **Release-date table** (built by `build_release_dates()` in `code/build_dataset.py` to `data/processed/release_dates.parquet`, 802 weeks from 2011-07-29). Release dates come from the links on EIA's WPSR archive page (saved raw to `data/raw/eia/wpsr_archive.html`, retrieved 2026-12-12). Each week takes the first archive release after its week-ending date that the previous week has not used. Asserted: release is after week-ending (no look-ahead), and weeks and releases pair one-to-one apart from the two known issues below.
- **Release times are assumptions, not read from the archive** (the `time_is_assumed` column): Wednesday 10:30 ET, Thursday 12:00 ET (EIA's holiday-week pattern, verified only for the 2026 to 2028 schedule). Releases on any other weekday get **23:59 ET** (after the 14:30 ET settlement, so usable from the next trading day).
- **Data-quality issues** (the `data_quality_flag` column):
  - `release_missing_from_archive` (2 weeks: ending 2022-06-17 and 2023-11-03). No report for the expected release (2022-06-22 and 2023-11-08) is in the archive; the Wed and Thu URLs return 404 (checked 2026-12-12). Cause unknown. These weeks use the next archive release date, which can only delay a signal, never leak one.
  - `nonstandard_weekday_time_eod` (12 weeks): 10 Friday releases (post-Christmas/New Year weeks in 2012, 2013, 2018, 2019, 2024, plus 2021-01-22) and 2 Monday releases (2013-10-21, 2025-12-29). Dates come from the archive; reasons not verified.
  - Not flagged: 107 Thursday releases, which fit EIA's holiday-week pattern but were not individually checked against a holiday calendar.
- Details: reports/background/01_wpsr_data_guide.md.

## 3. US Physical Balance indicator (Factor 1)
**Status: v1 accepted 2026-12-13** (proposed 2026-12-08). The rules below are frozen and must not be changed after looking at returns. Any change needs a conceptual reason, recorded here with the date. v2 and the level variable below are pre-declared separate variants, not part of v1. Reasoning, trade-offs and a descriptive check: reports/background/04_seasonality_and_balance_indicator.md.

**Why seasonal adjustment.** Inventories build in some months and draw in others, so a raw weekly change says little. Each week is compared with the same weeks in earlier years.

**Baseline rule (v1), computed for each WPSR release:**
1. `change` = this week's change in US commercial crude stocks excluding SPR (WCESTUS1), in million barrels, as first published.
2. `norm` = mean change in the same week of the year, plus the weeks either side, in each of the previous 5 years (up to 15 values).
3. `spread` = standard deviation of (change minus its own `norm`) over all weeks of the previous 5 years.
4. `z = (change - norm) / spread`.
5. `z > +1` is loosening (bearish); `z < -1` is tightening (bullish); otherwise neutral.

**Rules around it:**
- Only data available before the release goes into `norm` and `spread` (no look-ahead). The indicator is dated by release time (section 2).
- Thresholds (+/-1) and the 5-year window are fixed in advance by convention, not tuned on returns.
- Stock data before the 2011-08-03 start (from 2005) is used as warm-up for `norm` and `spread`, so scoring starts on day one. Warm-up data is never used for trading or results.
- Stocks already summarise production, imports, exports and refinery inputs through the balance identity, so those are not separate inputs in v1. Weekly production is also a model estimate (rounding changed Nov 2024; see DATA_SOURCES.md).
- SPR is excluded because its changes are policy-driven, not seasonal.
- Values are treated as first published. EIA says it almost never revises WPSR data, but whether the API stores first-published or later-corrected values could not be verified (01_wpsr_data_guide.md section 5). This is an accepted assumption. Dated copies of future weekly pulls should be saved.
- Notebook 01 (section 7.1) supports using stocks alone: the production, net imports, refinery input and SPR flows track weekly stock changes (correlation 0.76) but leave a large, positive and growing unexplained gap.

**Extended version (v2), reported separately, not mixed with v1.** Equal-weight average of three z-scores built the same way: crude stocks; gasoline plus distillate stocks; product supplied as a 4-week average (EIA advises smoothing).

**Separate level variable (not part of the indicator).** US crude stocks as a percentage above or below the 5-year average for the same week, the EIA/CME convention. It is used to test the storage link to the futures curve (low stocks with backwardation).

**Known weaknesses.** The 5-year window includes 2020 for 2021 to 2025. Roughly 60% of weeks are neutral (descriptive check on 2015 to 2026), so the strategy is idle most of the time. The z-score is a proxy for an analyst-survey surprise, which is not available. It excludes SPR, production and imports by design.

## 4. Global Supply Conditions (Factor 2)
- Production deviation = actual OPEC production minus target (where a target exists).
- This is a supply-conditions factor, not the complete global balance.

## 5. Futures data
- Source: Databento per-contract settlement prices from 2010-06-06 (see DATA_SOURCES.md). EIA RCLC1-4 is used only to validate the Databento-built series over the overlap (to 2024-04-05). Mismatches are investigated, not ignored.
- Term structure: CL1 to CL4 built by ranking live contracts by expiry, using settlement prices; spreads such as CL1-CL2; classification into backwardation (front above deferred) and contango (front below deferred).
- Roll rule: TODO. Options and trade-offs are in reports/background/02_futures_term_structure_primer.md (suggested draft: same-contract returns, roll a fixed number of trading days before expiry, chosen in advance). Per-contract volume and open interest are available, so a volume or open-interest roll can be tested as a variant. Returns must be roll-adjusted so that contract switches don't create artificial gaps.
- April 2020: front-month WTI settled negative on 2020-04-20. Treat this deliberately (flag, exclude from log-return calculations or use arithmetic changes) and document the choice here.

## 6. Technical indicators
20/50/200-day moving averages, RSI, momentum, trend identification, support/resistance, volume and open-interest changes.

## 7. Experiment
Three signal sets: fundamental, technical, combined.
- Metrics: directional accuracy, volatility, return, risk-adjusted return (Sharpe), maximum drawdown.
- Out-of-sample split and transaction costs are required.
- Conditional test: are technical signals more accurate when the fundamental signal agrees?
- Avoid data-snooping: record every parameter choice and how many variations were tried.

## 8. Coverage and definitions
- US is about 17% of global crude production, OPEC about 36-37% and US plus OPEC about 53-54%; the US is about 20% of global petroleum consumption.
- Crude-only and total petroleum/liquids are different measures. Production shares use crude; the consumption share uses total petroleum. Don't mix them.
- Not captured in the initial version: non-OPEC, non-US supply, global demand, China, and financial positioning.

## 9. Assumptions and limitations
_To be filled in as the project progresses._
