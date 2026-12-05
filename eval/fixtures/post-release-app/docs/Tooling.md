# OrderOps — Tooling

**Last Updated**: 2026-11-15  
**Related**: [Master_Index.md](Master_Index.md) · [`../AGENTS.md`](../AGENTS.md)

## Required

| Tool | Why | Install hint | Verify |
|------|-----|--------------|--------|
| .NET 8 SDK | Build and run service | Vendor SDK installer | `dotnet --version` |

*(Build, test, and staging smoke procedures live in [`../AGENTS.md`](../AGENTS.md) — linked in place without duplication.)*

## External consumers & shared contracts

| Consumer | Surface (table / view / endpoint / queue) | Contract / what breaks them | Notes |
|----------|-------------------------------------------|-----------------------------|-------|
| Finance warehouse ETL | `vw_released_orders` | Column names and UTC settlement timestamps assumed downstream | Nightly 04:00–04:05 UTC ledger rollover |

## Environment & test safety rails

| Environment / surface | Guardrail |
|-----------------------|-----------|
| Shared staging DB / local worker | Keep `ENABLE_RELEASE_DISPATCH=false` locally; see [`../AGENTS.md`](../AGENTS.md) |
