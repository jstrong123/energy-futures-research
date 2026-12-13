"""Project-wide settings: paths, date range, EIA series IDs.

All series IDs below were checked on 2026-12-08 against the titles and units on
EIA's own series pages (https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=<ID>&f=W
for weekly, f=D for daily). None needed correcting. Details and units:
reports/background/01_wpsr_data_guide.md. The 13 weekly IDs were confirmed against
API v2 on 2026-12-12 (titles and units matched). The daily futures/spot IDs are not yet tested through the API.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_RAW = ROOT / "data" / "raw"
DATA_MANUAL = ROOT / "data" / "manual"
DATA_PROCESSED = ROOT / "data" / "processed"

START_DATE = "2011-08-03"  # analysis start: first WPSR release date verifiable from EIA's archive
WARMUP_START = "2005-01-01"  # stocks for seasonal norms (futures warm-up starts 2010-06-07); never used for results

# Weekly WPSR series (verified 2026-12-08)
# Stocks are in thousand barrels; flows are in thousand barrels per day; utilisation is percent.
EIA_WEEKLY_SERIES = {
    "crude_stocks_commercial": "WCESTUS1",
    "spr_stocks": "WCSSTUS1",
    "crude_production": "WCRFPUS2",
    "crude_imports": "WCRIMUS2",
    "crude_exports": "WCREXUS2",
    "refinery_utilisation": "WPULEUS3",
    "refinery_crude_inputs": "WCRRIUS2",
    "gasoline_stocks": "WGTSTUS1",
    "distillate_stocks": "WDISTUS1",
    "products_supplied": "WRPUPUS2",
}

# Extra weekly series added 2026-12-08 (also verified on EIA series pages)
EIA_WEEKLY_EXTRA = {
    "crude_stocks_total_incl_spr": "WCRSTUS1",  # thousand barrels
    "cushing_stocks": "W_EPC0_SAX_YCUOK_MBBL",  # thousand barrels, excl. SPR
    "crude_net_imports": "WCRNTUS2",  # thousand b/d (cross-check for imports minus exports)
}

# Daily NYMEX WTI futures contracts 1-4 (IDs verified 2026-12-08, dollars per barrel)
# WARNING: EIA states "Futures prices after April 5, 2024, are not available".
# These four series end on 2024-04-05. Databento supplies the curve from 2010-06-06 (see DATA_SOURCES.md);
# EIA is used only to cross-check the overlap.
EIA_FUTURES_SERIES = {"CL1": "RCLC1", "CL2": "RCLC2", "CL3": "RCLC3", "CL4": "RCLC4"}
EIA_FUTURES_LAST_DATE = "2024-04-05"

# Daily Cushing WTI spot price (verified 2026-12-08; still updating)
EIA_SPOT_SERIES = {"wti_spot": "RWTC"}
