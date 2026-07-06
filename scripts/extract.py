"""
extract.py

This is the "E" in ETL. All it does is read the raw CSV into a pandas
dataframe and hand it off to the next stage. I kept this deliberately
simple - in a real pipeline this is where I'd swap in a database query,
an API call, or reading from S3, but the rest of the pipeline wouldn't
need to change since it just expects a dataframe back.
"""

import logging
import pandas as pd

logger = logging.getLogger("etl_pipeline")


def extract_data(source_path: str) -> pd.DataFrame:
    logger.info(f"Reading raw data from {source_path}")
    df = pd.read_csv(source_path)
    logger.info(f"Extracted {len(df)} rows, {len(df.columns)} columns")
    return df
