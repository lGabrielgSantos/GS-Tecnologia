## 2024-10-26 - Semantic Buttons for Toggles
**Learning:** This app frequently used `div` elements for interactive toggles, which harms accessibility. Refactoring these to `button` elements is a high-value micro-UX win but requires careful handling of default browser styles.
**Action:** When converting `div` to `button`, always add a CSS reset class (e.g., `background: transparent; border: none; padding: 0`) and verify with `button.class` specificity to ensure user-agent styles are overridden.
