"""
transform.py

This is where most of the actual work happens. My raw orders data has
the usual real-world problems: duplicate rows, missing values, dates in
three different formats, and inconsistent text casing. I clean all of
that up here and add a couple of derived columns that I'll use later
if I build a dashboard on top of this (Power BI / Tableau project).
"""

import logging
import pandas as pd

logger = logging.getLogger("etl_pipeline")


def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean and transform raw data, handling duplicates, missing values, and date formats."""
    initial_rows = len(df)

    # 1. Drop exact duplicate rows (simulating repeated records from source system)
    df = df.drop_duplicates()
    logger.info("Removed %s duplicate rows", initial_rows - len(df))

    # 2. Standardise text columns
    df["customer_name"] = df["customer_name"].str.strip().str.title()
    df["payment_mode"] = df["payment_mode"].str.strip().str.title()
    df["city"] = df["city"].str.strip().str.title()

    # 3. Handle missing city - I don't have a reliable way to backfill this,
    # so I mark it clearly instead of guessing
    df["city"] = df["city"].replace("", pd.NA).fillna("Unknown")

    # 4. Handle missing amount by recalculating from quantity * unit_price
    missing_amount_mask = df["amount"].isna() | (df["amount"] == "")
    df.loc[missing_amount_mask, "amount"] = (
        df.loc[missing_amount_mask, "quantity"] * df.loc[missing_amount_mask, "unit_price"]
    )
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
    logger.info("Recalculated %s missing amount values", missing_amount_mask.sum())

    # 5. Normalise the three different date formats into one
    df["order_date"] = pd.to_datetime(
        df["order_date"], format="mixed", dayfirst=False, errors="coerce"
    )
    bad_dates = df["order_date"].isna().sum()
    if bad_dates:
        logger.info("Dropped %s rows with unparseable dates", bad_dates)
        df = df.dropna(subset=["order_date"])

    # 6. Derived columns - useful later for BI dashboards
    df["order_month"] = df["order_date"].dt.to_period("M").astype(str)
    df["is_high_value"] = df["amount"] > 10000

    logger.info("Transform complete. Final row count: %s", len(df))
    return df
