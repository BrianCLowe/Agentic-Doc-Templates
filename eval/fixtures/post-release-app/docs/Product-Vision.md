# OrderOps — Product Vision

**Status**: draft  
**Last Updated**: 2026-11-15  
**Related**: [Master_Index.md](Master_Index.md)

## What this product is

System of record for commercial order approval holds, dual-approver escalation, and fulfillment release events before warehouse dispatch.

## What this product is NOT

- NOT the invoice ledger or tax calculation engine (owned upstream by BillingService)
- NOT the physical shipment carrier tracker (owned downstream by WarehouseFulfillment)

## End-state picture

Operators submit commercial orders into one authoritative approval-and-release pipeline.

- **Moving From → To**: Moving from nightly CSV batch exports (`v1_batch_export`) to event-driven outbox release notifications consumed by WarehouseFulfillment.
- **Sunset surfaces**: `v1_batch_export` archival flag on pre-2024 orders is read-only maintenance compatibility; never copy or extend it for new release flows.

## How the map fits

| Stem | Role in the whole |
|------|-------------------|
| ApprovalRouting | Evaluates commercial approval thresholds and idempotent webhook callbacks |
| OrderRelease | Dispatches approved orders across the settlement cutoff window |
| ReportingApi | Serves read-only operational summaries for finance reviewers |

## Assumptions (real forks only)

## Confirmed with user
