# Python ETL Pipeline - E-Commerce Orders

After my SQL project (UPI fraud analytics), I wanted to build something that
shows the other side of data engineering - actually moving and cleaning data,
not just querying it once it's already sitting in a nice table. So this
project is a small end-to-end ETL pipeline: it pulls in messy raw order data,
cleans it up, and loads it into a database.

## Why this dataset

I couldn't find a public dataset that was messy in exactly the way I wanted
to demonstrate (missing values, duplicate rows, three different date
formats), so I generated a synthetic e-commerce orders dataset myself with a
small script (`scripts/generate_data.py`). It's fake data, but the problems
in it - duplicates, blanks, inconsistent formatting - are the same kinds of
issues I'd expect to see in real transactional data from any source system.

## What the pipeline actually does

**Extract** (`scripts/extract.py`)
Reads the raw CSV into a pandas dataframe. Nothing fancy - the idea is that
if I ever swap this for a real source (a database query, an API, an S3
bucket), only this file needs to change.

**Transform** (`scripts/transform.py`)
This is where most of the work happens:
- Drops exact duplicate rows
- Fixes inconsistent text casing in names, cities, and payment modes
- Fills missing city values with "Unknown" instead of guessing
- Recalculates missing order amounts from quantity x unit price
- Parses three different date formats into one consistent format
- Adds two derived columns (`order_month`, `is_high_value`) that would be
  useful if I build a BI dashboard on top of this later

**Load** (`scripts/load.py`)
Writes the cleaned data into a SQLite database. I used SQLite instead of
MySQL on purpose - it means anyone can clone this repo and run the pipeline
immediately without setting up a database server first. The code itself is
basically the same shape as it would be for MySQL; if I pointed this at
MySQL, only the connection line in `load.py` would need to change, since
`df.to_sql()` works the same way either way.

## How to run it

```bash
pip install -r requirements.txt

# (optional) regenerate the raw dataset
python scripts/generate_data.py

# run the full pipeline
python pipeline.py
```

This produces `data/orders.db` (a SQLite database with a cleaned `orders`
table) and logs every step to `logs/pipeline.log`.

## A quick look at the result

Out of 2,540 raw rows, the pipeline removed 40 exact duplicates and
recalculated 87 rows that were missing an order amount, leaving 2,500 clean
rows loaded into the database.

## What I'd do differently in production

- Use MySQL or Postgres instead of SQLite, with proper connection pooling
- Add data validation (e.g. with `pandera` or `great_expectations`) instead
  of just logging counts
- Schedule it with something like Airflow instead of running it manually
- Load incrementally instead of replacing the whole table every run

## Project structure

```
python-etl-pipeline/
├── data/
│   └── raw_orders.csv
├── scripts/
│   ├── generate_data.py
│   ├── extract.py
│   ├── transform.py
│   └── load.py
├── logs/
│   └── pipeline.log
├── pipeline.py
├── requirements.txt
└── README.md
```

## Tools used

Python, pandas, SQLite
