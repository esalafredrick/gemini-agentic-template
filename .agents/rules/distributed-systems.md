---
trigger: model_decision
description: Apply when designing or coding distributed services, API gateways, message queues, caching layers, high-concurrency databases, or multi-service workflows.
---
# Distributed Systems, Concurrency & Resilience Rules (Tier 2)

- **Resilience by Default:** Every outbound network call must set explicit timeouts, bounded retries with exponential backoff + jitter, and circuit breakers for flaky dependencies.
- **Idempotency & Async:** Mutating APIs, webhooks, and queue consumers must be idempotent (using idempotency keys). Route failed async messages to Dead Letter Queues (DLQs) with alerting; use the Saga pattern instead of brittle distributed 2PC transactions.
- **Database & Concurrency Safety:** Prevent N+1 queries, index hot query paths, use connection pooling, and handle race conditions with optimistic/pessimistic or distributed locks. Plan partitioning/read-replicas only when justified by load budgets.
- **Observability & SLOs:** Emit structured JSON logs with correlation/trace IDs (OpenTelemetry), track golden signals (latency p95/p99, traffic, errors, saturation), and define SLIs/SLOs and error budgets before launch.
