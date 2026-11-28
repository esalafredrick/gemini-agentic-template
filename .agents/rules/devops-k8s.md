---
trigger: model_decision
description: Apply ONLY on projects using Docker, Kubernetes, microservices, Terraform/IaC, Helm, or cloud infrastructure automation.
---
# Enterprise DevOps, Containers & Kubernetes Rules (Tier 2)

- **Containers (Docker):** Use multi-stage builds, minimal pinned base images, non-root users, and `.dockerignore`. Never bake secrets into images; scan images in CI before pushing immutable SHA-tagged artifacts.
- **Kubernetes & GitOps:** Define CPU/memory `requests` and `limits`, `livenessProbe`, and `readinessProbe` on every Deployment. Prefer GitOps (ArgoCD/Flux) and Helm charts over manual `kubectl apply`.
- **Safe Rollouts & Scaling:** Use Rolling, Blue-Green, or Canary deployments with PodDisruptionBudgets and HorizontalPodAutoscalers (HPA). Every release must have a documented instant rollback path.
- **Infrastructure as Code (IaC):** Provision cloud resources declaratively (Terraform/Pulumi) with remote state locking, least-privilege IAM, and PR plan reviews—never click-ops in Production.
- **Supply Chain Hygiene:** Pin third-party GitHub Actions to full 40-character commit SHAs rather than mutable version tags.
