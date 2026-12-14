# CLAUDE.md

## Project
Research project: how do changes in the physical US crude oil market (plus OPEC supply) affect WTI futures prices, and how well does the futures market anticipate them? Compare fundamental, technical and combined approaches on historical data, then apply the findings in the CME trading simulator.

**Key objective:** understand how the physical market connects to the derivatives market. It is NOT to build a profitable strategy. Never tune results to look good.

The original brief is the PDF "Energy futures project 07-Dec".

## About the user
Joe is a relative beginner in futures and energy markets, with some trading and coding experience. This is a learning project.
- Briefly explain market concepts (contango, backwardation, roll, open interest, WPSR, etc.) the first time they appear, and explain why design choices are made. Don't dumb it down.
- Joe writes some code themselves and delegates other parts. Don't rewrite their code unprompted; suggest changes and explain them.
- Prefer simple, readable code over clever or heavy engineering.

## Decisions already made
- Python, pandas, parquet. Analysis starts **2011-08-03** (first WPSR release date verifiable from EIA's archive), same for all three approaches. Earlier data (stocks from 2005, Databento from 2010-06-07) is warm-up only, e.g. seasonal norms and the 200-day average.
- Balance indicator v1 (z-score of weekly commercial crude stock change vs same weeks of previous 5 years, ±1 thresholds) accepted 2026-12-13. Frozen: never tune on returns. Rules in METHODOLOGY.md section 3.
- Handle the April 2020 negative WTI price event deliberately (flag it, don't silently drop or let it break log returns).
- Futures data: Databento (GLBX.MDP3, CL, from 2010-06-06): per-contract settlement, volume, open interest, expiry; build CL1-CL4 ourselves. EIA RCLC1-4 (ends 2024-04-05) is only a cross-check of the overlap. Raw pulls are saved once, never re-pulled.
- Add CFTC Commitments of Traders (free, weekly, released Friday) for positioning and total open interest. 
- Master dataset is weekly. OPEC data is monthly: lag it and forward-fill.

## Non-negotiable rules
1. **No look-ahead bias.** EIA WPSR data is for the week ending Friday but released the following Wednesday 10:30 ET (later after holidays). Every fundamental signal is dated by RELEASE time. Store both the reference date and the release date. Any signal may only use information available at the time of the trade.
2. **Never fabricate data or results.** If a source can't be fetched or a number is unknown, say so. Hand-entered data (e.g. OPEC+ targets in data/manual/) needs a source URL/date for every row.
3. **Keep definitions consistent.** Crude oil production is not total petroleum/liquids. Don't mix them when computing shares.
4. **Report honestly**, including null or negative findings and limitations. Out-of-sample testing and transaction costs are required in the backtest.
5. Don't commit .env or large raw data.

## Folder map
- `data/raw/` untouched downloads (eia/, opec/, market/), gitignored
- `data/manual/` hand-built, sourced CSVs (tracked)
- `data/processed/` cleaned and merged datasets, gitignored
- `code/` flat reusable modules (see below); notebooks import them via `sys.path.append('../code')`
- `notebooks/` one per research step, numbered
- `reports/` figures and `findings.md` (the Step 5 write-up)
- `simulator/` market views and trade screenshots for Step 6
- Root docs: README.md, METHODOLOGY.md, DATA_SOURCES.md, TRADE_JOURNAL.md

## Code modules (code/)
- `config.py` paths, EIA series IDs, date range
- `fetch_data.py` downloads (EIA API, OPEC, market data) into data/raw/
- `build_dataset.py` cleans and merges into data/processed/, aligns on release dates
- `fundamentals.py` weekly changes, net imports, balance indicator (tightening / neutral / loosening)
- `term_structure.py` spreads, contango/backwardation, roll logic
- `technicals.py` MAs (20/50/200), RSI, momentum, support/resistance, volume/OI
- `backtest.py` signals for the three approaches, engine, metrics

## Conventions
- Run from the repo root. Paths come from `config.py`, never hard-coded.
- The API key comes from `.env` (`EIA_API_KEY`).
- Add assertions/visual checks for date alignment and roll logic (no separate test suite).
- Keep METHODOLOGY.md and DATA_SOURCES.md up to date when definitions or sources change.

## Keeping docs current (without bloat)
- When a material decision or change happens (data source, definition, roll rule, module/folder change, phase completed), update the relevant doc in the same session and say what changed. Don't wait to be asked.
- Put detail in the right place: definitions in METHODOLOGY.md, sources in DATA_SOURCES.md, progress in the README checklist, results in reports/findings.md.
- CLAUDE.md is read every session, so keep it short (aim for under ~100 lines). Record only decisions and rules, one line each. Replace outdated entries instead of appending, and link to other docs for detail.
- Don't log history or narrate work in CLAUDE.md; git history does that.

## Workflow status
See the checklist in README.md.
