# Snowflake Analytics Patterns

Layered warehouse analytics patterns — staging, an incremental merge, and a dashboard-ready mart — with the Snowflake SQL in `sql/` and a runnable local twin in Python (SQLite) so every pattern is tested, not just described.

All data is synthetic, all code is original and clean-room, and no proprietary code, data, schema names, or internal system details from any employer are included. No company names or real personal data appear anywhere in this repo.

## The problem

Warehouse code rots in predictable ways: business logic leaks into staging, loads become full reloads, and dashboards query raw tables directly. Each pattern here exists to stop one of those.

## What it does

- **Staging (rename and cast only):** `sql/01_staging.sql` — no business logic, so a staging bug is always a type bug, never a logic bug.
- **Incremental merge:** `sql/02_incremental_merge.sql` — upsert on the business key instead of a full reload; the local runner dedupes on the same key.
- **Daily revenue mart:** `sql/03_mart_daily_revenue.sql` — one row per day, clustered on the date dashboards filter on.
- **Warehouse operating notes:** `sql/04_warehouse_notes.md` — sizing, auto-suspend, clustering, least-privilege grants, and credit monitoring.
- **Validation + quarantine:** records with an unknown status, a negative total, or a duplicate id are quarantined with reasons; only clean records reach the mart.
- **Counts everywhere:** rows in / rows out / rejected are logged and returned with every build.
- **Config separated from logic:** allowed statuses and thresholds live in `config/warehouse.json`, validated before any row is read.

## Architecture — Before / After

### Before
Full reloads, logic scattered across layers, and dashboards on raw tables: slow, expensive, and hard to debug.

### After
Staging stays mechanical, the merge owns upserts, marts own business logic, and readers only ever touch marts.

```mermaid
flowchart LR
    R[Raw orders] --> S[Staging<br/>rename + cast only]
    S --> M[Incremental merge<br/>upsert on key]
    M --> G[Mart<br/>daily revenue]
    V[Validate + quarantine] -.-> S
```

| Earlier issues | Risk | Impact after |
|---|---|---|
| Full reload on every run | Cost and runtime grow with history, not with new data | Merge loads only what changed |
| Business logic in staging | The same rule implemented three different ways | One layer owns each kind of logic |
| Dashboards on raw tables | A raw schema change breaks every dashboard | Marts are the stable contract readers depend on |

## Setup

```bash
python3 -m venv .venv
.venv/bin/pip install -e ".[dev]"
```

## Run

```bash
.venv/bin/snowflake-patterns-build
PYTHONPATH=src python3 -m snowflake_patterns.cli
.venv/bin/python -m pytest -q
```

The generated dataset includes three intentional bad rows (unknown status, negative total, duplicate id), so quarantine fires on a first run: expect rows in 203, rows out 200, rejected 3, and a three-row daily revenue mart.

## Layout

- `sql/` — the Snowflake-dialect patterns plus warehouse operating notes
- `src/snowflake_patterns/` — typed local runner: `config`, `schema`, `build`, `cli`, `generate_data`
- `config/warehouse.json` — allowed statuses and thresholds, separated from logic
- `tests/` — pytest suite covering counts, quarantine reasons, the mart, and config errors
