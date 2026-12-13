"""Download raw data into data/raw/. Nothing here cleans or merges data."""
import json
import os
import time
from datetime import datetime, timezone

import pandas as pd
import requests
from dotenv import load_dotenv

from config import DATA_RAW, EIA_WEEKLY_SERIES, EIA_WEEKLY_EXTRA, ROOT

EIA_BASE = "https://api.eia.gov/v2/seriesid/PET.{series}.W"
EIA_MAX_ROWS = 5000  # API page limit; weekly history is ~2,300 rows so one page is enough


def fetch_eia_weekly(force=False):
    """Download every weekly EIA series in config.py to data/raw/eia/<SERIES_ID>.json.

    Raw pulls are saved once and never re-pulled: a series whose file already
    exists is skipped unless force=True. Each file stores the untouched API
    response plus when it was pulled and the URL used (never the API key).
    """
    load_dotenv(ROOT / ".env")
    key = os.getenv("EIA_API_KEY")
    if not key:
        raise RuntimeError("EIA_API_KEY not found. Add it to .env (see README Setup).")

    out_dir = DATA_RAW / "eia"
    out_dir.mkdir(parents=True, exist_ok=True)

    all_series = {**EIA_WEEKLY_SERIES, **EIA_WEEKLY_EXTRA}
    for name, series_id in all_series.items():
        path = out_dir / f"{series_id}.json"
        if path.exists() and not force:
            print(f"skip   {series_id} ({name}): already saved")
        else:
            url = EIA_BASE.format(series=series_id)
            r = requests.get(url, params={"api_key": key, "length": EIA_MAX_ROWS}, timeout=30)
            r.raise_for_status()
            payload = r.json()
            saved = {
                "pulled_at_utc": datetime.now(timezone.utc).isoformat(),
                "url": url,  # no key
                "response": payload["response"],
            }
            path.write_text(json.dumps(saved))
            print(f"pulled {series_id} ({name})")
            time.sleep(0.5)  # be polite to the API
        check_eia_file(path, series_id)


def check_eia_file(path, series_id):
    """Sanity checks on a saved EIA file. Runs on every call, including skipped files."""
    resp = json.loads(path.read_text())["response"]
    data = resp["data"]

    assert len(data) > 0, f"{series_id}: no rows"
    assert int(resp["total"]) == len(data), f"{series_id}: API total {resp['total']} != rows {len(data)} (truncated?)"
    assert {row["series"] for row in data} == {series_id}, f"{series_id}: unexpected series id in rows"
    assert len({row["units"] for row in data}) == 1, f"{series_id}: mixed units"

    dates = pd.to_datetime([row["period"] for row in data]).sort_values()
    assert dates.is_unique, f"{series_id}: duplicate dates"
    assert (dates.dayofweek == 4).all(), f"{series_id}: some week-ending dates are not Fridays"

    gaps = dates.to_series().diff().dropna()
    gaps = gaps[gaps != pd.Timedelta(days=7)]
    print(f"       {data[0]['units']:>6} | {dates[0].date()} to {dates[-1].date()} | {len(data)} rows | "
          f"{len(gaps)} gaps | {data[0]['series-description']}")
    if len(gaps):
        print(f"       WARNING gaps (not 7 days apart) at: {[d.date() for d in gaps.index]}")


WPSR_ARCHIVE_URL = "https://www.eia.gov/petroleum/supply/weekly/archive/"


def fetch_wpsr_archive(force=False):
    """Save EIA's WPSR archive index page to data/raw/eia/wpsr_archive.html.

    The API only gives week-ending dates. The archive page links one report per
    release and the release date is in each link (e.g. wpsr_2026_01_22), so this
    page is our source for true release dates. Saved once; never re-pulled unless force=True.
    """
    path = DATA_RAW / "eia" / "wpsr_archive.html"
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and not force:
        print(f"skip   wpsr_archive.html: already saved")
        return path
    r = requests.get(WPSR_ARCHIVE_URL, headers={"User-Agent": "Mozilla/5.0 (research script)"}, timeout=30)
    r.raise_for_status()
    assert "wpsr_2011_08_03" in r.text, "archive page no longer lists the first release (2011-08-03)"
    path.write_text(r.text)
    print(f"pulled wpsr_archive.html ({len(r.text):,} characters)")
    return path


# TODO: fetch_eia_futures()  -> data/raw/eia/
# TODO: fetch_market_data()  -> data/raw/market/ (yfinance CL=F: price, volume)
# TODO: OPEC MOMR is mostly PDF - download manually into data/raw/opec/ and note it in DATA_SOURCES.md

if __name__ == "__main__":
    fetch_eia_weekly()
    fetch_wpsr_archive()
