# Data Sources

Register of every data source. Update it when adding or changing a source. EIA series IDs were verified on 2026-12-08 against EIA's series pages (titles and units). The 13 weekly IDs were then confirmed through API v2 on 2026-12-12; the daily futures/spot IDs are not yet tested through the API.

## EIA Weekly Petroleum Status Report (WPSR)
- Page: https://www.eia.gov/petroleum/supply/weekly/
- API: https://www.eia.gov/opendata/ (free key, goes in `.env`)
- Frequency: weekly; reference week ends Friday; released Wednesday 10:30 ET.
- Plan: download CSV/XLS first to understand the data, then automate via the API.
- Release timing: standard Wednesday 10:30 ET. Holiday-week releases move to Thursday 12:00 ET (2026 to 2028 schedule: https://www.eia.gov/petroleum/supply/weekly/schedule.php). The true release date of each past week comes from the archive page: https://www.eia.gov/petroleum/supply/weekly/archive/ (date in each report URL; links found only from 2011-08-03 onwards). Saved raw to `data/raw/eia/wpsr_archive.html` (retrieved 2026-12-12; 800 releases to 2026-12-09). Two expected releases are absent from it (2022-06-22, 2023-11-08); see METHODOLOGY.md section 2.
- API pull: weekly series fetched 2026-12-12 via API v2 (`/v2/seriesid/PET.<ID>.W`) to `data/raw/eia/<ID>.json`. All 13 IDs returned the expected titles and units. The API gives the week-ending date only, no release time.
- Revisions: EIA says it almost never revises WPSR data; the monthly PSM is the definitive version. Save a dated copy of each weekly pull.
- Collection: weekly cut-off sample (about 90% of monthly volume); production is a model estimate; exports from US Customs data (since Aug 2016).
- Full guide: reports/background/01_wpsr_data_guide.md.

| Variable | Series ID (verified 2026-12-08) |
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
| Crude stocks incl. SPR (extra) | WCRSTUS1 |
| Cushing crude stocks (extra) | W_EPC0_SAX_YCUOK_MBBL |
| Crude net imports (extra) | WCRNTUS2 |

Units: stocks in thousand barrels; flows in thousand b/d (multiply by 7 to compare with a weekly stock change). Weekly crude production was rounded to the nearest 100,000 b/d until the week ending 2024-11-15, then to 1,000 b/d. No weekly series ID found for the crude "adjustment"; compute it as disposition minus supply (see guide). WCRIMUS2 probably includes SPR imports (inferred from titles; WCEIMUS2 is the commercial-only series).

## Futures prices and curve: Databento (primary)
- Dataset GLBX.MDP3 (CME Globex), parent symbol `CL.FUT`, history from 2010-06-06 (first trading day 2010-06-07). Pull from the start: the 2010-06 to 2011-08 data is warm-up for the 200-day average and spread history. Paid, usage-based; account has free credit.
- Three pulls, estimated cost on 2026-12-08: `statistics` $6.77 (settlement price, cleared volume, open interest per contract), `definition` $12.93 (contract details incl. expiry), `ohlcv-1d` $7.81 (daily bars). Total about $27.50.
- Save every raw pull to `data/raw/market/` immediately; re-downloading is billed again. Test script: `databento_test.py` (cost check only).
- Build CL1-CL4 by ranking live contracts by expiry. Use the settlement price (2:30 pm ET), not the bar close.
- Open interest and cleared volume normally publish on the following UTC date, so date them by publication to avoid look-ahead.
- `CL.FUT` also returns calendar-spread instruments; filter to outright contracts.
- Unverified: the exact field name for expiry in `definition`, and pre-built continuous symbols (not used).

## EIA daily WTI prices and futures (cross-check)
- Role: validation only. Compared against the Databento-built CL1-CL4 over 2010-06 to 2024-04. Analysis starts 2011-08-03, so EIA is not needed for earlier months.
- NYMEX futures contracts 1-4: RCLC1 to RCLC4 (verified), daily, dollars per barrel. **EIA states "Futures prices after April 5, 2024, are not available": the series end on 2024-04-05.** Databento supplies the curve after that date.
- Cushing spot price: RWTC (verified), daily, still updating (runs to Dec 2026).
- Used for term structure and calendar spreads. No volume or open interest.

## Market data: volume, open interest, continuous price
- Yahoo Finance via `yfinance` (`CL=F`): front month only; check how it handles rolls.
- Role now: optional free cross-check of front-month price and volume only. Per-contract volume and open interest come from Databento.

## OPEC
- Monthly Oil Market Report (MOMR): https://www.opec.org/ (secondary-sources production table). Tables are often PDFs, so expect partial manual extraction.
- OPEC+ targets and cuts: from OPEC press releases of meeting decisions. Hand-built in `data/manual/opec_plus_targets.csv`, with a source URL for every row.
- Frequency: monthly; lag to publication date.

## Geopolitical / event log (optional)
- `data/manual/events.csv`: date, description, source. Examples: 2020-04 price collapse, 2022 Russia invasion, OPEC+ meeting decisions.

## CFTC Commitments of Traders (planned, free supplement)
- Weekly positioning (managed money, commercials) and total crude futures open interest.
- Data is for Tuesday, released Friday: date by release time, as with EIA.
- Not per-contract and not volume. Positioning data; per-contract volume and open interest come from Databento.
- Per-contract volume and open interest now come from Databento (see above).

## Optional extras for later (not initial version)
- Global production/demand (EIA STEO, IEA OMR), non-OPEC production, China activity.
