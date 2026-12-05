# ApprovalRouting

**Last Updated**: 2026-12-04  
**Last reconciled with code**: 2026-12-04

## Overview & Entry Points

Evaluates commercial order thresholds and holds high-value orders for a second finance approver.

- **Primary entry points**: `src/ApprovalRouting/ApprovalRouter.cs`

## Domain Rules & Why

- **Dual-approval cutoff (`>= $25,000`)** — Audit policy (`docs/decisions/adr-004-dual-approval-cutoff.md`).

## Invariants & Load-Bearing Quirks

- **Do not "clean up" `ExpectedRowVersion` callback deduplication** — Prevents at-least-once webhook retries from double-transitioning approval state.
