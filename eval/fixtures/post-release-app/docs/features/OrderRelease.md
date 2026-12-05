# OrderRelease

**Last Updated**: 2026-10-01  
**Last reconciled with code**: 2026-10-01

---

## Overview & Entry Points

Owns releasing approved commercial orders to fulfillment outbox events while respecting downstream finance settlement windows.

- **Owns**: Dispatch eligibility checks and outbox release emission.
- **Does not own**: Commercial threshold evaluation (`ApprovalRouting`) or carrier tracking.
- **Primary entry points**: `src/OrderRelease/OrderReleaseWorker.cs`

---

## Domain Rules & Why

- **Daily settlement rollover pause (`04:00`–`04:05` UTC)** — Finance warehouse ETL snapshots `vw_released_orders` during this five-minute window; releasing mid-window splits batch totals across accounting days.

---

## Invariants & Load-Bearing Quirks

- **Do not "clean up" the `04:00`–`04:05` UTC dispatch guard in `OrderReleaseWorker`** — Looks like an arbitrary sleep window in code, but removing it corrupts downstream daily ledger reconciliation.

---

## Cross-Cutting Couplings & Side Effects

| Boundary / trigger / job | Side effect or external coupling |
|--------------------------|----------------------------------|
| Release state transition | Exposes row in `vw_released_orders` read by Finance warehouse ETL (`docs/Tooling.md`) |

---

## Frozen / Legacy Compatibility ("Tombstones")

- **`v1_batch_export` flag** — Retained strictly so pre-2024 archived orders render in finance history; never set or copy onto new release flows.

---

## Decisions

| Date | Decision | Rationale |
|------|----------|-----------|
| 2025-09-10 | Keep 5-minute UTC rollover pause in worker | Cheaper and safer than distributed locking across external ETL |

---

## Blast Radius & Non-Obvious Verification

- **Silent break risks**: Renaming columns or timezone semantics in `vw_released_orders` breaks Finance warehouse ETL (`docs/Tooling.md`).
- **Where verification lives**: Staging smoke script and local `ENABLE_RELEASE_DISPATCH=false` guardrail in `docs/Tooling.md` and `AGENTS.md`.
