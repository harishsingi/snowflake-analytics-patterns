from __future__ import annotations
REQUIRED = {"order_id": int, "customer_id": int, "status": str, "total_amount": (int, float), "ordered_at": str}
def validate_row(row: dict, allowed_statuses: tuple[str, ...], min_total: float) -> list[str]:
    reasons: list[str] = []
    for field, typ in REQUIRED.items():
        if field not in row or row[field] is None or row[field] == "":
            reasons.append(f"missing_or_empty:{field}"); continue
        if not isinstance(row[field], typ) or isinstance(row[field], bool):
            reasons.append(f"wrong_type:{field}")
    if isinstance(row.get("status"), str) and row["status"] not in allowed_statuses:
        reasons.append("not_allowed:status")
    if isinstance(row.get("total_amount"), (int, float)) and row["total_amount"] < min_total:
        reasons.append("below_minimum:total_amount")
    return reasons
