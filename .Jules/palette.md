## 2023-10-27 - Semantic HTML for Interactive Elements
**Learning:** Legacy codebase used `div` elements with class names for interactive toggles (menu, close), relying on CSS `::before` for icons and JS listeners on classes. This is inaccessible to keyboard and screen reader users.
**Action:** Replace `div.toggle` with `button.toggle` adding `aria-label` and `type="button"`. Ensure CSS resets are applied to `button` to match the visual design, and update any tag-specific CSS selectors (e.g., `div.icon-close` -> `.icon-close`).
