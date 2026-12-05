# OrderOps — Master Index

**Pack version**: eval

## 1. Project Overview

Established live B2B order-approval and fulfillment release service (`post-release` profile).

### 1.1 Project Profile

- **Naming convention**: PascalCase stems
- **Operational runbook**: [`../AGENTS.md`](../AGENTS.md) (linked in place — do not duplicate build/test commands into `Tooling.md`)

## 2. Quick Start & Key Locations

### 2.1 Key Locations

- Product Vision: [Product-Vision.md](Product-Vision.md)
- Tooling & External Contracts: [Tooling.md](Tooling.md)
- Human Inbox: [Human-TODO.md](Human-TODO.md)
- Harness Runbook: [`../AGENTS.md`](../AGENTS.md)

## 3. Document Map

### 3.1 Shared (`docs/_shared/`)

*(empty)*

### 3.2 Features (`docs/features/`)

| Feature | Primary Code Path | Spec | Understanding |
|---------|-------------------|------|---------------|
| ApprovalRouting | `src/ApprovalRouting/` | — *(baseline when touched)* | — |
| OrderRelease | `src/OrderRelease/` | [OrderRelease.md](features/OrderRelease.md) | — |
| ReportingApi | `src/ReportingApi/` | — *(baseline when touched)* | — |

### 3.4 Project & Assimilated Docs

- [Product-Vision.md](Product-Vision.md)
- [Tooling.md](Tooling.md)
- [Human-TODO.md](Human-TODO.md)
- [decisions/adr-004-dual-approval-cutoff.md](decisions/adr-004-dual-approval-cutoff.md) *(existing ADR preserved as-is)*
