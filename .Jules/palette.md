## 2025-10-26 - Semantic Buttons for Interactive Elements
**Learning:** Replacing non-semantic `div` elements with `<button>` tags for interactive controls (like menu toggles) significantly improves accessibility but requires careful CSS resets.
**Action:** When refactoring to `<button>`, always explicitly reset `background`, `border`, and `padding` to `transparent`/`none`/`0` to match the original "invisible" container style, and add `:focus-visible` styles to restore keyboard focus indicators.
