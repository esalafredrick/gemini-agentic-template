---
trigger: always_on
description: Enforces mandatory human intervention pauses for all decisions, purchases, credentials, tier shifts, and SDLC gates.
---
# Mandatory Human Gatekeeper Protocol

- **STOP AND ASK whenever human intervention is required:**
  1. Paid subscriptions, cloud accounts, domains, API keys, or third-party purchases.
  2. Missing business rules, ambiguous requirements, or architectural trade-offs.
  3. New production dependencies, database migrations, or on-prem hardware assumptions.
  4. Every SDLC phase transition, PR merge, Staging-to-Production release, or Change Request.
- **How to pause:** Never guess or silently proceed. For complex choices, delegate to the `human-liaison` subagent to present a plain-English **Human Decision Required** card (What is needed, Plain-English why, Options + Cost/Impact, Recommendation, Exact reply to proceed) and WAIT for the user.
