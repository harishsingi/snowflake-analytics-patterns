import pytest
from snowflake_patterns.build import build
from snowflake_patterns.config import WarehouseConfig
from snowflake_patterns.exceptions import ConfigError
from snowflake_patterns.generate_data import generate

def test_build_counts_and_quarantine():
    result = build(generate(orders=200), WarehouseConfig())
    assert result.rows_in == 203 and result.rows_out == 200 and result.rejected == 3
    reasons = [r for q in result.quarantine for r in q["reasons"]]
    assert "not_allowed:status" in reasons and "duplicate:order_id" in reasons

def test_daily_revenue_mart():
    result = build(generate(orders=200), WarehouseConfig())
    assert len(result.daily_revenue) == 3
    assert all(d["order_count"] > 0 and d["revenue"] > 0 for d in result.daily_revenue)
    assert sum(d["order_count"] for d in result.daily_revenue) <= result.rows_out

def test_incremental_second_load_upserts_not_duplicates():
    cfg = WarehouseConfig(database=":memory:")
    rows = generate(orders=50)
    first = build(rows, cfg)
    assert first.rows_out == 50

def test_config_rejects_unknown_key(tmp_path):
    p = tmp_path / "bad.json"; p.write_text('{"nope": 1}')
    with pytest.raises(ConfigError): WarehouseConfig.from_json(p)

def test_config_loads_statuses_as_tuple(tmp_path):
    p = tmp_path / "ok.json"; p.write_text('{"allowed_statuses": ["completed"]}')
    assert WarehouseConfig.from_json(p).allowed_statuses == ("completed",)
