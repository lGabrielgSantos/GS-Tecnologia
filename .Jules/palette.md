## 2025-02-18 - Semantic HTML Migration for Icons
**Learning:** This project uses `div` elements with class-based icons (e.g., `<div class="toggle icon-menu">`) for interactive controls. This pattern lacks accessibility (keyboard support, ARIA roles).
**Action:** When refactoring to semantic `<button>` elements, be sure to reset default button styles (background, border, padding) and update CSS selectors that might be targeting the element type (e.g., `div.icon-menu` -> `.icon-menu`). Also check for layout/stacking context changes (like overlapping icons).
