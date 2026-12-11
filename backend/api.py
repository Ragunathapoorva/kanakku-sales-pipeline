"""Run: uvicorn api:app --reload"""
import sqlite3
from contextlib import closing

from fastapi import HTTPException
from pydantic import BaseModel

from app import DB, app


class Query(BaseModel):
    sql: str


def read(sql):
    if not DB.exists():
        raise HTTPException(404, "Upload a file first")
    try:  # read-only connection: queries cannot change data
        with closing(sqlite3.connect(DB.as_uri() + "?mode=ro", uri=True)) as con:
            con.row_factory = sqlite3.Row
            return [dict(r) for r in con.execute(sql).fetchmany(200)]
    except sqlite3.Error as error:
        raise HTTPException(400, str(error))


@app.get("/api/stats")
def stats():
    return {
        "kpi": read("SELECT SUM(total_revenue) revenue, COUNT(*) orders, SUM(quantity) units FROM sales")[0],
        "products": read("SELECT product, SUM(total_revenue) revenue FROM sales GROUP BY product ORDER BY revenue DESC"),
        "errors": read("SELECT transaction_id, reason FROM rejected"),
    }


@app.post("/api/query")
def query(q: Query):
    if not q.sql.strip().lower().startswith("select"):
        raise HTTPException(400, "Only SELECT queries are allowed")
    return read(q.sql)
