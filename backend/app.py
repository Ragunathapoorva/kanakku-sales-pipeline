"""BusinessPulse backend. Keep businesspulse.html in the same folder.
pip install fastapi uvicorn python-multipart pandas
uvicorn app:app --reload    ->  http://127.0.0.1:8000  (API tester: /docs)
"""
import sqlite3
from contextlib import closing
from pathlib import Path

import pandas as pd
from fastapi import FastAPI, HTTPException, UploadFile
from fastapi.responses import FileResponse
from pydantic import BaseModel

BASE = Path(__file__).parent
DB = BASE / "businesspulse.db"
COLS = ["transaction_id", "transaction_date", "customer_name",
        "product", "quantity", "unit_price"]
app = FastAPI(title="BusinessPulse")


class Contact(BaseModel):
    name: str
    email: str
    message: str


def transform(df):
    """Return (clean rows, rejected rows with a reason)."""
    df = df.apply(lambda c: c.str.strip())
    iso = pd.to_datetime(df.transaction_date, format="%Y-%m-%d", errors="coerce")
    dmy = pd.to_datetime(df.transaction_date, format="%d/%m/%Y", errors="coerce")
    df["date"] = iso.fillna(dmy)
    for col in ["quantity", "unit_price"]:
        df[col] = pd.to_numeric(df[col].str.replace(",", ""), errors="coerce")

    reason = pd.Series("", index=df.index)
    checks = [
        (df.transaction_id == "", "Missing ID"),
        (df.transaction_id.duplicated(), "Duplicate"),
        (df.date.isna(), "Invalid date"),
        (df["product"] == "", "Missing product"),
        (~(df.quantity > 0), "Invalid quantity"),
        (~(df.unit_price > 0), "Invalid price"),
    ]
    for failed, text in checks:
        reason[failed & (reason == "")] = text

    clean = df[reason == ""].copy()
    clean["transaction_date"] = clean.date.dt.strftime("%Y-%m-%d")
    clean["customer_name"] = clean.customer_name.replace("", "Unknown").str.title()
    clean["product"] = clean["product"].str.title()
    clean["total_revenue"] = clean.quantity * clean.unit_price
    rejected = df[reason != ""][COLS].astype(str).assign(reason=reason[reason != ""])
    return clean[COLS + ["total_revenue"]], rejected


@app.get("/")
def home():
    return FileResponse(BASE / "businesspulse.html")


@app.post("/api/upload")
def upload(file: UploadFile):
    try:
        df = pd.read_csv(file.file, dtype=str, keep_default_na=False)
    except (ValueError, UnicodeDecodeError) as error:
        raise HTTPException(400, f"Could not read CSV: {error}")
    df.columns = df.columns.str.strip().str.lower()
    missing = set(COLS) - set(df.columns)
    if missing:
        raise HTTPException(400, f"Missing columns: {sorted(missing)}")
    clean, rejected = transform(df)
    with closing(sqlite3.connect(DB)) as con:
        clean.to_sql("sales", con, if_exists="replace", index=False)
        rejected.to_sql("rejected", con, if_exists="replace", index=False)
    return {"clean": len(clean), "rejected": len(rejected),
            "revenue": float(clean.total_revenue.sum())}


@app.post("/contact")
def contact(c: Contact):
    with closing(sqlite3.connect(DB)) as con, con:
        con.execute("CREATE TABLE IF NOT EXISTS contacts"
                    "(name TEXT, email TEXT, message TEXT,"
                    " created TEXT DEFAULT CURRENT_TIMESTAMP)")
        con.execute("INSERT INTO contacts(name, email, message) VALUES (?,?,?)",
                    (c.name, c.email, c.message))
    return {"saved": True}
