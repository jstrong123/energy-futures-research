"""Clean raw data and merge into the weekly master dataset (data/processed/).

Key rule: align fundamentals on RELEASE date (Wednesday 10:30 ET), not week-ending date,
to avoid look-ahead bias. Keep both dates as columns.
"""
import json
import re

import pandas as pd

from config import DATA_RAW, DATA_PROCESSED

FIRST_RELEASE = pd.Timestamp("2011-08-03")  # first release verifiable from EIA's archive
# Assumed release times (ET). Wednesday is the standard; Thursday is the holiday-week
# exception per EIA's schedule page. These are assumptions, not read from the archive.
RELEASE_TIMES = {2: "10:30", 3: "12:00"}  # weekday number -> time (Mon=0, Wed=2, Thu=3)
# Releases on any other weekday (10 Fridays, 2 Mondays) have no known time. Use end of day:
# after the 14:30 ET settlement, so the signal is only usable from the next trading day.
EOD_TIME = "23:59"

# DATA QUALITY ISSUE: weeks whose own release is absent from EIA's archive page.
# Checked 2026-12-12: the standard Wed and Thu report URLs for these two releases
# (2022-06-22/23 and 2023-11-08/09) all return 404. We don't know why (never published,
# bundled into a later report, or filed elsewhere). These weeks are given the NEXT archive
# release date, which can only delay a signal, never leak one.
KNOWN_MISSING_RELEASE_WEEKS = [pd.Timestamp("2022-06-17"), pd.Timestamp("2023-11-03")]


def build_release_dates():
    """Match every week-ending Friday to its true release date. Saves data/processed/release_dates.parquet.

    Release dates come from the links on EIA's WPSR archive page (the date is in each URL).
    The EIA API gives only the week-ending date, so this table is what makes
    release-date alignment possible.
    """
    # 1. Release dates from the archive page (links end in .html for 2011, .php afterwards)
    html = (DATA_RAW / "eia" / "wpsr_archive.html").read_text()
    found = re.findall(r"wpsr_(\d{4})_(\d{2})_(\d{2})\.(?:php|html)", html)
    releases = pd.Series(sorted({pd.Timestamp(f"{y}-{m}-{d}") for y, m, d in found}), name="release_date")
    assert releases.iloc[0] == FIRST_RELEASE, f"first release is {releases.iloc[0].date()}, expected {FIRST_RELEASE.date()}"

    # 2. Week-ending dates from a saved EIA series (all WPSR series share the same weeks)
    data = json.loads((DATA_RAW / "eia" / "WCESTUS1.json").read_text())["response"]["data"]
    weeks = pd.Series(sorted(pd.to_datetime([row["period"] for row in data])), name="week_ending")
    weeks = weeks[weeks >= FIRST_RELEASE - pd.Timedelta(days=7)].reset_index(drop=True)  # week ending 2011-07-29 onward
    is_missing = weeks.isin(KNOWN_MISSING_RELEASE_WEEKS)
    assert is_missing.sum() == len(KNOWN_MISSING_RELEASE_WEEKS), "a known-missing week is not in the EIA data"

    # 3. Match weeks to releases in order. Each week takes the first release after its week-ending
    #    date that the previous week has not already used. This handles 2013-10 and 2025-12, where a
    #    Monday release was followed two days later by a Wednesday one.
    normal_weeks = weeks[~is_missing]
    matched, last = [], pd.Timestamp.min
    for w in normal_weeks:
        later = releases[(releases > w) & (releases > last)]
        assert len(later), f"no release left for week ending {w.date()}"
        last = later.iloc[0]
        matched.append(last)
    table = pd.DataFrame({"week_ending": normal_weeks.values, "release_date": matched})

    # 4. Strict check: apart from the known-missing weeks, weeks and releases pair up exactly
    assert len(table) == len(releases), (
        f"{len(releases)} releases but {len(table)} weeks: matching is not one-to-one beyond the known issues")
    assert table["release_date"].is_unique, "two weeks matched the same release"

    # 5. Known-missing weeks take the next archive release (the release of the following week)
    rows = []
    for w in weeks[is_missing]:
        nxt = table.loc[table["week_ending"] > w, "release_date"].iloc[0]
        rows.append({"week_ending": w, "release_date": nxt})
    table = pd.concat([table, pd.DataFrame(rows)]).sort_values("week_ending").reset_index(drop=True)

    lag = (table["release_date"] - table["week_ending"]).dt.days
    assert (lag > 0).all(), "a release date is not after its week-ending date"  # no look-ahead
    table["release_lag_days"] = lag

    # 6. Release time (Wed 10:30 / Thu 12:00 ET are assumptions) and data-quality flags
    weekday = table["release_date"].dt.dayofweek
    times = weekday.map(RELEASE_TIMES)
    no_time = times.isna()
    stamp = pd.to_datetime(table["release_date"].dt.strftime("%Y-%m-%d") + " " + times.fillna(EOD_TIME))
    table["release_time_et"] = stamp.dt.tz_localize("America/New_York")
    table["release_weekday"] = table["release_date"].dt.day_name()
    table["time_is_assumed"] = True
    table["data_quality_flag"] = ""
    table.loc[no_time, "data_quality_flag"] = "nonstandard_weekday_time_eod"
    table.loc[table["week_ending"].isin(KNOWN_MISSING_RELEASE_WEEKS), "data_quality_flag"] = "release_missing_from_archive"

    # Report everything that isn't a plain Wednesday release 5 days after week-ending
    unusual = table[(table["release_lag_days"] != 5) | (table["release_weekday"] != "Wednesday")]
    print(f"{len(table)} weeks; {len(unusual)} not a standard Wednesday/5-day release:")
    print(unusual[["week_ending", "release_date", "release_weekday", "release_lag_days", "data_quality_flag"]]
          .to_string(index=False))

    DATA_PROCESSED.mkdir(parents=True, exist_ok=True)
    table.to_parquet(DATA_PROCESSED / "release_dates.parquet", index=False)
    print(f"\nsaved {len(table)} rows: {table['week_ending'].iloc[0].date()} to {table['week_ending'].iloc[-1].date()}")
    return table


# TODO: load_eia_weekly(), add release_date
# TODO: load_futures(), handle the April 2020 negative prices
# TODO: load_opec(), lag to publication date then forward-fill
# TODO: build_master_weekly() -> data/processed/master_weekly.parquet

if __name__ == "__main__":
    build_release_dates()
