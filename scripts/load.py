"""
load.py

This is the "L" in ETL - writing the cleaned data somewhere useful.

I used SQLite here instead of MySQL so the whole project runs out of
the box without anyone needing to set up a database server just to
test my code. The logic is basically identical to MySQL though -
if I wanted to point this at MySQL instead, I'd just swap this
connection for a pymysql/SQLAlchemy connection and the rest of the
script (df.to_sql) stays the same. I noted that in the README too.
"""

import logging
import sqlite3
import pandas as pd

logger = logging.getLogger("etl_pipeline")


def load_data(df: pd.DataFrame, db_path: str, table_name: str = "orders") -> None:
    """Load cleaned DataFrame into SQLite database."""
    logger.info("Loading %s rows into %s (table: %s)", len(df), db_path, table_name)
    conn = sqlite3.connect(db_path)
    try:
        df.to_sql(table_name, conn, if_exists="replace", index=False)
        conn.commit()
        logger.info("Load complete")
    finally:
        conn.close()
