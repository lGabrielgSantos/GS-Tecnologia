## 2024-05-23 - Interactive Elements Semantics
**Learning:** Using `div` elements for interactive toggles (like mobile menus) blocks accessibility features like keyboard navigation and screen reader announcements.
**Action:** Always replace `div` based toggles with `<button>` elements, ensuring `aria-label` is present and default styles are reset. Adding `:focus-visible` styles is critical for keyboard users.
