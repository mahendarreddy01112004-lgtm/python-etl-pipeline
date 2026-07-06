"""
generate_data.py

I wrote this small script just to create a fake e-commerce orders dataset
for my ETL project. I intentionally messed it up a bit (missing values,
duplicate rows, inconsistent date formats) so the pipeline actually has
something real to clean up. In a real job this "dirty data" step wouldn't
exist because I'd be pulling from an actual source system, but for a
portfolio project I need something to extract from.
"""

import csv
import random
from datetime import datetime, timedelta

random.seed(42)

FIRST_NAMES = ["Aarav", "Vivaan", "Aditya", "Priya", "Ananya", "Diya",
               "Kabir", "Ishaan", "Meera", "Rohan", "Sara", "Aryan"]
LAST_NAMES = ["Sharma", "Verma", "Reddy", "Iyer", "Nair", "Gupta",
              "Patel", "Singh", "Rao", "Kumar"]
CITIES = ["Bangalore", "Hyderabad", "Mumbai", "Chennai", "Pune", "Delhi", "Kolkata"]
CATEGORIES = ["Electronics", "Grocery", "Fashion", "Home", "Books", "Beauty"]
PAYMENT_MODES = ["UPI", "Credit Card", "Debit Card", "Cash on Delivery", "Net Banking"]

DATE_FORMATS = ["%Y-%m-%d", "%d-%m-%Y", "%d/%m/%Y"]  # inconsistent on purpose


def random_date():
    start = datetime(2024, 1, 1)
    days_offset = random.randint(0, 545)
    d = start + timedelta(days=days_offset)
    fmt = random.choice(DATE_FORMATS)
    return d.strftime(fmt)


def generate_rows(n=2500):
    rows = []
    for i in range(1, n + 1):
        name = f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"
        city = random.choice(CITIES)
        category = random.choice(CATEGORIES)
        payment_mode = random.choice(PAYMENT_MODES)
        quantity = random.randint(1, 5)
        unit_price = round(random.uniform(99, 15000), 2)
        amount = round(quantity * unit_price, 2)

        row = {
            "order_id": f"ORD{10000 + i}",
            "customer_name": name,
            "city": city,
            "category": category,
            "quantity": quantity,
            "unit_price": unit_price,
            "amount": amount,
            "payment_mode": payment_mode,
            "order_date": random_date(),
        }

        # sprinkle in messiness so the transform step has real work to do
        roll = random.random()
        if roll < 0.05:
            row["city"] = ""  # missing value
        elif roll < 0.09:
            row["amount"] = ""  # missing value
        elif roll < 0.12:
            row["customer_name"] = row["customer_name"].upper()  # inconsistent casing
        elif roll < 0.15:
            row["payment_mode"] = row["payment_mode"].lower()

        rows.append(row)

    # throw in some exact duplicate rows, like a system re-sending records
    dupes = random.sample(rows, 40)
    rows.extend(dupes)
    random.shuffle(rows)
    return rows


def main():
    rows = generate_rows()
    fieldnames = ["order_id", "customer_name", "city", "category", "quantity",
                  "unit_price", "amount", "payment_mode", "order_date"]

    out_path = "/home/claude/python-etl-pipeline/data/raw_orders.csv"
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {len(rows)} rows to {out_path}")


if __name__ == "__main__":
    main()
