from __future__ import annotations
import json
from dataclasses import dataclass, field
from pathlib import Path
from .exceptions import ConfigError
@dataclass(frozen=True)
class WarehouseConfig:
    database: str = ":memory:"
    min_order_total: float = 0.0
    allowed_statuses: tuple[str, ...] = ("completed", "refunded")
    def validate(self) -> None:
        if not self.allowed_statuses: raise ConfigError("allowed_statuses must not be empty")
        if self.min_order_total < 0: raise ConfigError("min_order_total must be >= 0")
    @classmethod
    def from_json(cls, path: str | Path) -> "WarehouseConfig":
        try: raw = json.loads(Path(path).read_text())
        except FileNotFoundError as e: raise ConfigError(f"config not found: {path}") from e
        except json.JSONDecodeError as e: raise ConfigError(f"config is not valid JSON: {e}") from e
        known = set(cls.__dataclass_fields__); unknown = set(raw) - known
        if unknown: raise ConfigError(f"unknown config keys: {sorted(unknown)}")
        if "allowed_statuses" in raw: raw["allowed_statuses"] = tuple(raw["allowed_statuses"])
        cfg = cls(**raw); cfg.validate(); return cfg
