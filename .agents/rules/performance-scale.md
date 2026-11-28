---
trigger: model_decision
description: Apply when building pages, hero videos, high-resolution image galleries, API data fetching, caching, or state management.
---
# Performance & High-Concurrency Rules

- **Media off the app server:** Never serve large hero videos or raw high-res product images from the local `/public` folder in production. Use a streaming/image CDN (e.g., Cloudflare Stream/R2, Cloudinary) with AVIF/WebP and explicit width/height attributes to prevent layout shift (CLS < 0.1).
- **Hero video optimization:** Always provide a lightweight WebP `poster` image for instant first paint, keep loops compressed (WebM + MP4 or HLS), and use `autoPlay`, `muted`, `loop`, and `playsInline`.
- **Edge caching & static rendering:** Prefer Static Site Generation (SSG) or Incremental Static Regeneration (ISR) for public catalog and landing pages so traffic spikes hit the CDN edge instead of the origin database.
- **Core Web Vitals budget:** Target LCP < 2.5s on mobile 4G, lazy-load below-the-fold assets, and avoid unnecessary client-side JavaScript bundles.
- **Decoupled API layer:** Isolate all network calls behind a typed service layer with request deduplication and caching (e.g., TanStack Query). Never scatter raw `fetch()` calls inside UI components.
