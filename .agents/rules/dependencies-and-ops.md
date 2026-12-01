---
trigger: model_decision
description: Apply when installing npm packages, configuring logging/error tracking, adding forms/APIs, or setting up rate limiting and bot protection.
---
# Dependencies, Observability & Cost Protection Rules

- **Human gate for new dependencies:** NEVER install a new production dependency (`npm install <pkg>`) without first explaining why it is needed, its bundle impact, and getting explicit user approval.
- **Observability from day one:** Wire structured error tracking (e.g., Sentry) and request/correlation IDs into API routes and server actions—never swallow errors silently in empty `catch` blocks.
- **Rate limiting & bot protection:** Every public form, inquiry endpoint, auth route, or write API must enforce rate limiting and bot protection (e.g., Cloudflare Turnstile / WAF) to prevent spam and runaway cloud bills.
