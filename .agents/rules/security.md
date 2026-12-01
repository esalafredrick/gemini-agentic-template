---
trigger: model_decision
description: Apply when implementing authentication, authorization, payments, API endpoints, form inputs, secrets handling, or user data storage.
---
# Security & Data Protection Rules

- **Zero hardcoded secrets:** Never place API keys, tokens, DB credentials, or webhook secrets in source code. Always read from environment variables and document keys in `.env.example`.
- **Validate all inputs:** Validate and sanitize every request body, query param, and URL param at the boundary using a strict schema validator (e.g., Zod).
- **Parameterized queries only:** Never concatenate user input into SQL, NoSQL, or shell commands.
- **Auth & authorization checks:** Enforce authentication and role/ownership checks on every protected route and server action—never rely on frontend-only hiding.
- **Safe error handling:** Never leak stack traces, internal SQL errors, or sensitive user PII in API responses or client logs.
