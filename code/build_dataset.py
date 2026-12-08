"""Clean raw data and merge into the weekly master dataset (data/processed/).

Key rule: align fundamentals on RELEASE date (Wednesday 10:30 ET), not week-ending date,
to avoid look-ahead bias. Keep both dates as columns.
"""
# TODO: load_eia_weekly(), add release_date
# TODO: load_futures(), handle the April 2020 negative prices
# TODO: load_opec(), lag to publication date then forward-fill
# TODO: build_master_weekly() -> data/processed/master_weekly.parquet
