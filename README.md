# Energy Futures: Physical Fundamentals and WTI Futures Prices

**Research question:** How do changes in the physical oil market affect WTI futures prices, and how effectively do futures markets anticipate changes in physical supply and demand?

The aim is to understand how the physical commodity market connects to the financial derivatives market, rather than to develop a profitable trading strategy.

## Approach
Two physical factors feed into the WTI futures market:

- **Factor 1, US Physical Balance:** inventories, production, imports/exports, refinery activity, product demand (EIA weekly)
- **Factor 2, Global Supply Conditions:** OPEC production versus OPEC+ targets (monthly)
- **WTI futures market:** price, curve (term structure), volume/open interest, technical indicators

Three approaches are tested against history (from 3 August 2011): **fundamental**, **technical** and **combined**. The findings are then applied in the CME trading simulator.

Coverage: US plus OPEC is roughly 53-54% of global crude production. This is large but not the whole market; the limitations are documented in [METHODOLOGY.md](METHODOLOGY.md).

## Repository layout
| Path | Contents |
|---|---|
| `data/raw/` | Untouched downloads (gitignored) |
| `data/manual/` | Hand-built, sourced CSVs (OPEC+ targets, events) |
| `data/processed/` | Cleaned and merged datasets (gitignored) |
| `code/` | Reusable Python modules |
| `notebooks/` | One notebook per research step |
| `reports/` | Figures and [findings](reports/findings.md) |
| `simulator/` | Market views and trades for the CME simulator |
| `METHODOLOGY.md`, `DATA_SOURCES.md`, `TRADE_JOURNAL.md` | Documentation |

## Setup
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env     # add your free EIA API key and your Databento key (DATABENTO_API_KEY)
```
Raw and processed data are not committed. Regenerate them with `code/fetch_data.py` and `code/build_dataset.py`.

## Progress checklist
Sub-steps are the working order and can be changed as we learn; tick them off as they finish.

- [x] 0. Setup
  - [x] venv, `requirements.txt`, `.env` with `EIA_API_KEY` and `DATABENTO_API_KEY`
  - [x] Check Databento cost estimate before any pull (pull is one-shot, never re-pulled)
- [ ] 1. Fundamentals: EIA weekly data (CSV exploration, then API), OPEC production/targets, balance indicator
  - [x] `fetch_data.py`: pull EIA WPSR series (from 2005 for warm-up) to `data/raw/eia/`
  - [x] **Your exploration:** browse the raw EIA data yourself in `notebooks/01_eia_exploration.ipynb` (plot stocks, production, imports; look at seasonality, gaps, units, holiday release delays). Note questions or surprises in the notebook
  - [x] Release-date table: reference date (week ending Fri) to release timestamp, with assertions (release is after reference, gaps are sensible, holiday delays)
  - [ ] `fundamentals.py`: weekly changes, net imports, seasonal norms, balance indicator (tightening / neutral / loosening); notebook 02
  - [ ] OPEC production (monthly, lagged, forward-filled) and sourced OPEC+ targets in `data/manual/`
- [ ] 2. Futures: CL1-CL4, term structure, front vs deferred, volume/OI, rolls, curve vs fundamentals
  - [ ] Databento CL pull (settlement, volume, OI, expiry) from 2010-06-06 to `data/raw/market/`
  - [ ] **Your exploration:** browse the raw Databento contracts yourself (a new scratch notebook, e.g. `notebooks/02a_futures_exploration.ipynb`): plot a few contracts' prices, volume and OI around expiry, look at the 2020 negative-price days, and see what a roll looks like before we define the rule
  - [ ] Build CL1-CL4 with roll logic; cross-check against EIA RCLC1-4; flag April 2020 negative prices
  - [ ] CFTC Commitments of Traders (positioning, total OI)
  - [ ] `term_structure.py`: spreads, contango/backwardation; notebooks 03 and 06
  - [ ] `build_dataset.py`: weekly master dataset aligned on release dates
- [ ] 3. Technicals: MAs, RSI, momentum, support/resistance, volume/OI
- [ ] 4. Experiment: fundamental vs technical vs combined backtests
- [ ] 5. Conclusions: `reports/findings.md`
- [ ] 6. Simulator: market views, trades, `TRADE_JOURNAL.md`

## Key results
_To be completed after Step 5._
