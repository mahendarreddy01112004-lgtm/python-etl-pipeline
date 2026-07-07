"""
pipeline.py

Main entry point. Runs extract -> transform -> load in order and logs
everything so if something breaks at 2am I can actually figure out
what happened instead of just seeing a stack trace.

Run it with:
    python pipeline.py
"""

import logging
import os
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), "scripts"))

from extract import extract_data
from transform import transform_data
from load import load_data

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RAW_DATA_PATH = os.path.join(BASE_DIR, "data", "raw_orders.csv")
DB_PATH = os.path.join(BASE_DIR, "data", "orders.db")
LOG_PATH = os.path.join(BASE_DIR, "logs", "pipeline.log")


def setup_logging():
    """Set up logging handlers for the ETL pipeline."""
    logger = logging.getLogger("etl_pipeline")
    logger.setLevel(logging.INFO)

    file_handler = logging.FileHandler(LOG_PATH)
    console_handler = logging.StreamHandler()

    formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    return logger


def run_pipeline():
    """Execute the complete ETL pipeline: extract, transform, and load."""
    logger = setup_logging()
    logger.info("=== Pipeline started ===")

    try:
        raw_df = extract_data(RAW_DATA_PATH)
        clean_df = transform_data(raw_df)
        load_data(clean_df, DB_PATH, table_name="orders")
        logger.info("=== Pipeline finished successfully ===")
    except Exception as e:
        logger.exception("Pipeline failed: %s", e)
        raise


if __name__ == "__main__":
    run_pipeline()
