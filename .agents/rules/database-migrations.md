---
trigger: model_decision
description: Apply when creating, editing, or reviewing database schemas, ORM models, SQL migrations, or data backfills.
---
# Zero-Downtime Database Migration Rules

- **Expand-and-contract only:** Never rename or drop a live column/table in the same deployment as code changes.
  1. **Expand:** Add the new column/table as nullable or with a safe default.
  2. **Migrate:** Deploy code that writes to both old and new, then backfill existing rows in small batches.
  3. **Contract:** Remove the old column/table only in a later release after verifying zero reads.
- **Reversible by default:** Every migration must include a tested rollback strategy (`down` script or documented reversal steps).
- **No long table locks:** Use concurrent/online index creation where supported and avoid full-table rewrites on large tables.
- **Staging rehearsal required:** Every migration must be dry-run against Staging (including rollback) before Production release.
