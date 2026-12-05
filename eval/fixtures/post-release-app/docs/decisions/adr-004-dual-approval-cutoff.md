# ADR-004: Dual-Approval Threshold and Row-Version Idempotency

**Date**: 2025-06-18  
**Status**: Accepted

## Context

Commercial orders at or above `$25,000` require a second finance approver under audit policy. Upstream payment webhooks retry at-least-once on network timeouts.

## Decision

- Hold orders `>= 25000` USD in `PendingSecondApprover` until a distinct second approver confirms.
- Deduplicate approval callbacks by `ExpectedRowVersion` so webhook retries return `NoOpDuplicate` instead of double-transitioning state.
