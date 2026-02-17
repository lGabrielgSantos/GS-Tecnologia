# Palette's Journal

## 2026-02-17 - [Semantic Elements & Visual Regression]
**Learning:** Replacing `div` toggles with `button` toggles introduces browser default styles (border, background, padding) that break visual design if not explicitly reset.
**Action:** Always include a CSS reset for `background: none; border: none; padding: 0;` when refactoring `div`-based interactive elements to `button` elements to maintain the original design.
