---
trigger: model_decision
description: Apply when building or styling UI components, layouts, typography, colors, animations, or responsive pages.
---
# Design System & Brand Consistency Rules

- **Design tokens only:** Never hardcode arbitrary hex colors, random pixel spacing, or one-off font sizes. Use the project's centralized design tokens / Tailwind theme variables.
- **No generic template drift:** Every new page or component must match the typography scale, spacing rhythm, and motion easing established in the foundation Work Package.
- **Luxury & polish standards:** Maintain generous whitespace, crisp image aspect ratios, subtle transitions, and zero layout shift across Mobile (375px), Tablet (768px), and Desktop (1440px).
- **Accessible by default:** Use semantic HTML (`<header>`, `<main>`, `<section>`, `<button>`), visible focus rings, and WCAG AA color contrast.
