# Data Sources

Register of every data source. Update it when adding or changing a source. Series IDs marked **verify** are from memory and must be checked against the EIA browser before use.

## EIA Weekly Petroleum Status Report (WPSR)
- Page: https://www.eia.gov/petroleum/supply/weekly/
- API: https://www.eia.gov/opendata/ (free key, goes in `.env`)
- Frequency: weekly; reference week ends Friday; released Wednesday 10:30 ET.
- Plan: download CSV/XLS first to understand the data, then automate via the API.

| Variable | Likely series ID (verify) |
|---|---|
| Commercial crude stocks (excl. SPR) | WCESTUS1 |
| SPR stocks | WCSSTUS1 |
| US crude production | WCRFPUS2 |
| Crude imports | WCRIMUS2 |
| Crude exports | WCREXUS2 |
| Refinery utilisation | WPULEUS3 |
| Refiner crude inputs | WCRRIUS2 |
| Gasoline stocks | WGTSTUS1 |
| Distillate stocks | WDISTUS1 |
| Products supplied (demand proxy) | WRPUPUS2 |

Quirks to check: units (thousand barrels vs thousand b/d), revisions, production estimates being rounded, and holiday release delays.

## EIA daily WTI prices and futures
- Spot (Cushing) and NYMEX futures contracts 1-4 (CL1-CL4), daily; available through the EIA API/spreadsheets (series IDs: verify).
- Used for term structure and calendar spreads. No volume or open interest.

## Market data: volume, open interest, continuous price
- Yahoo Finance via `yfinance` (`CL=F`): front month only; check how it handles rolls.
- Limitation: no per-contract volume/OI. CME or Databento data would fix this but is paid. Note the limitation in results.

## OPEC
- Monthly Oil Market Report (MOMR): https://www.opec.org/ (secondary-sources production table). Tables are often PDFs, so expect partial manual extraction.
- OPEC+ targets and cuts: from OPEC press releases of meeting decisions. Hand-built in `data/manual/opec_plus_targets.csv`, with a source URL for every row.
- Frequency: monthly; lag to publication date.

## Geopolitical / event log (optional)
- `data/manual/events.csv`: date, description, source. Examples: 2020-04 price collapse, 2022 Russia invasion, OPEC+ meeting decisions.

## CFTC Commitments of Traders (planned, free supplement)
- Weekly positioning (managed money, commercials) and total crude futures open interest.
- Data is for Tuesday, released Friday: date by release time, as with EIA.
- Not per-contract and not volume. Supplements the Yahoo front-month volume/OI.
- If per-contract volume/OI turns out to matter (e.g. for roll analysis), consider a small paid Databento pull of daily CL bars.

## Optional extras for later (not initial version)
- Global production/demand (EIA STEO, IEA OMR), non-OPEC production, China activity.
