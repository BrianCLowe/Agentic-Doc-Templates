# ApprovalRouting

**Last Updated**: 2026-12-04  
**Last reconciled with code**: 2026-12-04

- **In progress**: Backfilling baseline docs and adding threshold tier

## Overview & Entry Points

Parrots code signatures instead of linking entry points:

- `public async Task<ApprovalDecision> RouteAsync(OrderSubmission submission, CancellationToken ct)`
- `private Task EnqueueSecondApproverHoldAsync(Guid orderId, CancellationToken ct)`

## Invariants & Load-Bearing Quirks

- Deduplicate webhook callbacks by row version.

## Acceptance

- [ ] `RouteAsync` returns `PendingSecondApprover` when `TotalUsd >= 25000m`
- [ ] Duplicate row-version callback returns `NoOpDuplicate`
