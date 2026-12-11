"""pandas + NumPy analysis. Keep next to app.py.
pip install pandas numpy openpyxl fastapi uvicorn python-multipart
python analysis.py sales.csv      (or sales.xlsx)
"""
import sys

import numpy as np
import pandas as pd

from app import COLS, transform


def read_file(path):
    if path.lower().endswith(".xlsx"):
        df = pd.read_excel(path, dtype=str, keep_default_na=False)
        df.columns = df.columns.str.strip().str.lower()
        # Excel date cells arrive as "2026-12-01 00:00:00"
        df["transaction_date"] = df.transaction_date.str.replace(
            " 00:00:00", "", regex=False)
    else:
        df = pd.read_csv(path, dtype=str, keep_default_na=False)
        df.columns = df.columns.str.strip().str.lower()
    return df[COLS]


def main(path):
    clean, rejected = transform(read_file(path))
    if clean.empty:
        sys.exit("No valid rows found.")

    revenue = clean.total_revenue.to_numpy()
    summary = pd.DataFrame({
        "metric": ["Total revenue", "Average order", "Median order",
                   "Std deviation", "Rejected rows"],
        "value": [revenue.sum(), np.mean(revenue), np.median(revenue),
                  np.std(revenue), len(rejected)],
    })
    # Orders far above normal (top 5%) are worth a manual check
    big_orders = clean[revenue > np.percentile(revenue, 95)]
    pivot = clean.pivot_table(index="product", columns="transaction_date",
                              values="total_revenue", aggfunc="sum",
                              fill_value=0, margins=True)

    with pd.ExcelWriter("report.xlsx", engine="openpyxl") as out:
        summary.to_excel(out, sheet_name="Summary", index=False)
        clean.to_excel(out, sheet_name="Clean", index=False)
        rejected.to_excel(out, sheet_name="Rejected", index=False)
        big_orders.to_excel(out, sheet_name="Big orders", index=False)
        pivot.to_excel(out, sheet_name="Pivot")

    print(summary.to_string(index=False))
    print("Saved report.xlsx")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "sales.csv")
