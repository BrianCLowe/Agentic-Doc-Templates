# OrderOps — Agent Operations Runbook

- Build & unit tests: `dotnet test OrderOps.sln --configuration Release`
- Staging verification: run smoke checks from `scripts/smoke-staging.sh`; never enable scheduled dispatch workers against shared staging.
