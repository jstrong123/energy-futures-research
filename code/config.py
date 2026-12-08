"""Project-wide settings: paths, date range, EIA series IDs.

Series IDs are from memory - verify each one in the EIA API browser
(https://www.eia.gov/opendata/browser/) before relying on it.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_RAW = ROOT / "data" / "raw"
DATA_MANUAL = ROOT / "data" / "manual"
DATA_PROCESSED = ROOT / "data" / "processed"

START_DATE = "2010-01-01"

# Weekly WPSR series (verify)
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

# Daily NYMEX WTI futures contracts 1-4 (verify IDs)
EIA_FUTURES_SERIES = {"CL1": "RCLC1", "CL2": "RCLC2", "CL3": "RCLC3", "CL4": "RCLC4"}
