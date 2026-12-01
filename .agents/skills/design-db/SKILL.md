---
name: design-db
description: Principal Database Architect. Designs and locks the relational schema, ERD, constraints, concurrency locks, and indexing strategy in docs/02c-database-schema.md for human review BEFORE /architect or application code.
---
# Database Schema & Data Integrity Design (`/design-db`)

## Objective
Act as a Principal Database Architect. Translate locked business requirements into a normalized, race-condition-safe database design in `docs/02c-database-schema.md` and pause for explicit human approval before any API design or code is written.

## Tier Applicability
- **TIER_0_STATIC:** Skip this skill (no database required).
- **TIER_1_WEB_SAAS & TIER_2_ENTERPRISE:** Mandatory right after `/validate-specs` and before `/architect`.

## Strict Engineering Rules
- **Zero Application Code:** Do NOT write ORM migrations, SQL execution scripts, or app code during this phase—design on paper first.
- **Money Precision:** Never use `FLOAT` or `DOUBLE` for currency. Store monetary values as integer minor units (`BIGINT` cents/paisa) or exact `DECIMAL(12,2)` alongside an explicit ISO-4217 currency code (`LKR`, `USD`).
- **Timestamps:** Store all timestamps in UTC (`TIMESTAMPTZ`).
- **Concurrency & Double-Sell Protection:** For unique 1-of-1 inventory or limited stock, define an explicit state machine (e.g., `AVAILABLE` -> `RESERVED` with `reserved_until` -> `SOLD`) and document the exact row-locking or atomic transaction strategy.
- **Payment & Webhook Idempotency:** Enforce `UNIQUE` constraints on external payment/gateway transaction IDs so duplicate webhook deliveries never double-process an order.
- **Deletion Safety:** Never cascade-delete financial orders, invoices, or audit history (`ON DELETE RESTRICT`). Use soft-delete or status columns for catalog items.
- **Media & PII Boundaries:** Never store raw images, videos, or PDFs as `BLOB`/`BYTEA` inside the database—store object-storage URLs/keys and metadata only. Clearly label all PII columns.
- **Justified Indexing:** Every index must name the exact application query it speeds up (avoid blindly indexing every column).

## Execution Steps
1. Read `AGENTS.md`, `docs/01-requirements.md`, and `.agents/rules/database-migrations.md`.
2. Generate **`docs/02c-database-schema.md`** containing:
   - **Visual ERD:** A clean Mermaid `erDiagram` showing all tables and cardinalities.
   - **Table-by-Table Specification:** Columns, exact SQL types, `NOT NULL`, `DEFAULT`, `UNIQUE`, `CHECK`, and Foreign Keys with `ON DELETE` rules.
   - **State Machines & Locking:** Step-by-step lifecycle for critical flows (e.g., 1-of-1 gem reservation, checkout timeout release, payment webhook reconciliation).
   - **Index Plan:** Table, indexed columns, and the exact query pattern justifying each index.
   - **Data Retention & Seed Data:** Initial admin/settings records (such as configurable checkout thresholds).
3. Present a plain-English summary (plus key schema trade-offs) via `human-liaison` and pause at **Human Gate 2B (Database Review)** for explicit approval before `/architect`.