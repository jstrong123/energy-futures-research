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
- [ ] 0. Setup (environment, EIA API key)
- [ ] 1. Fundamentals: EIA weekly data (CSV exploration, then API), OPEC production/targets, balance indicator
- [ ] 2. Futures: CL1-CL4, term structure, front vs deferred, volume/OI, rolls, curve vs fundamentals
- [ ] 3. Technicals: MAs, RSI, momentum, support/resistance, volume/OI
- [ ] 4. Experiment: fundamental vs technical vs combined backtests
- [ ] 5. Conclusions: `reports/findings.md`
- [ ] 6. Simulator: market views, trades, `TRADE_JOURNAL.md`

## Key results
_To be completed after Step 5._
