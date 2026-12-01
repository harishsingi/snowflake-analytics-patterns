from __future__ import annotations
import argparse, json
from dataclasses import asdict
from pathlib import Path
from .build import build
from .config import WarehouseConfig
from .generate_data import generate
def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="snowflake-patterns-build")
    ap.add_argument("--config", default="config/warehouse.json")
    ap.add_argument("--orders", type=int, default=200)
    args = ap.parse_args(argv)
    cfg = WarehouseConfig.from_json(args.config) if Path(args.config).exists() else WarehouseConfig()
    result = build(generate(orders=args.orders), cfg)
    print(json.dumps(asdict(result), indent=2, default=str))
    return 0
if __name__ == "__main__": raise SystemExit(main())
