from __future__ import annotations
import random
def generate(orders: int = 200, seed: int = 7) -> list[dict]:
    """Synthetic retail orders across three days, plus three bad rows."""
    rng = random.Random(seed)
    days = ["2026-11-28", "2026-11-29", "2026-11-30"]
    out: list[dict] = []
    for i in range(1, orders + 1):
        out.append({"order_id": i, "customer_id": rng.randint(1, 40),
                    "status": "completed" if rng.random() < 0.9 else "refunded",
                    "total_amount": round(rng.uniform(5, 400), 2),
                    "ordered_at": f"{rng.choice(days)}T{rng.randint(0,23):02d}:15:00"})
    out.append({"order_id": orders + 1, "customer_id": 1, "status": "mystery", "total_amount": 10.0, "ordered_at": "2026-11-30T10:00:00"})
    out.append({"order_id": orders + 2, "customer_id": 1, "status": "completed", "total_amount": -3.0, "ordered_at": "2026-11-30T10:00:00"})
    out.append({"order_id": 1, "customer_id": 1, "status": "completed", "total_amount": 10.0, "ordered_at": "2026-11-30T10:00:00"})
    return out
