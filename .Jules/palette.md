## 2026-02-19 - [Icon-Only Div Controls]
**Learning:** This static site uses `div` elements with icon classes for interactive controls, which is an inaccessible pattern.
**Action:** When refactoring to `<button>`, ensure to reset `background`, `border`, and `padding` to match the original icon-only look, and update any tag-specific CSS selectors (e.g., `div.icon-close`).
