from __future__ import annotations
import sqlite3
from dataclasses import dataclass, field
from .config import WarehouseConfig
from .logging_config import get_logger
from .schema import validate_row
log = get_logger(__name__)
@dataclass
class BuildResult:
    rows_in: int = 0
    rows_out: int = 0
    rejected: int = 0
    quarantine: list[dict] = field(default_factory=list)
    daily_revenue: list[dict] = field(default_factory=list)
def build(rows: list[dict], config: WarehouseConfig) -> BuildResult:
    result = BuildResult(rows_in=len(rows))
    seen: set[int] = set(); clean: list[dict] = []
    for row in rows:
        reasons = validate_row(row, config.allowed_statuses, config.min_order_total)
        oid = row.get("order_id")
        if isinstance(oid, int) and oid in seen: reasons.append("duplicate:order_id")
        if isinstance(oid, int): seen.add(oid)
        if reasons: result.quarantine.append({"row": row, "reasons": reasons})
        else: clean.append(row)
    result.rejected = len(result.quarantine); result.rows_out = len(clean)
    con = sqlite3.connect(config.database)
    try:
        con.execute("CREATE TABLE orders (order_id INTEGER PRIMARY KEY, customer_id INTEGER, status TEXT, total_amount REAL, ordered_at TEXT)")
        con.executemany("INSERT INTO orders VALUES (:order_id, :customer_id, :status, :total_amount, :ordered_at)", clean)
        cur = con.execute("SELECT substr(ordered_at,1,10) AS order_date, COUNT(*) AS order_count, ROUND(SUM(total_amount),2) AS revenue FROM orders WHERE status='completed' GROUP BY 1 ORDER BY 1")
        result.daily_revenue = [{"order_date": d, "order_count": c, "revenue": r} for d, c, r in cur.fetchall()]
    finally: con.close()
    log.info("build rows_in=%d rows_out=%d rejected=%d mart_rows=%d", result.rows_in, result.rows_out, result.rejected, len(result.daily_revenue))
    return result
