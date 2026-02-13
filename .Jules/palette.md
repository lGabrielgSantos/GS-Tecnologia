## 2024-05-24 - Interactive Div Pattern
**Learning:** This codebase uses `div` elements for interactive icons (e.g., menu toggles), which lack keyboard accessibility and semantic meaning. These are styled using class names like `toggle icon-menu`.
**Action:** When refactoring these to `button` elements, ensure to reset default button styles (background, border, padding) and update any CSS selectors that might be tag-specific (e.g., `div.icon-close` -> `.icon-close`). Add `aria-label` for screen reader support.
