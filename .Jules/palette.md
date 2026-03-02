
## 2024-05-14 - Interactive Elements Refactoring
**Learning:** Legacy UI elements such as mobile menu toggles were implemented as `<div>` tags, making them inaccessible to keyboard and screen reader users. Refactoring these requires updating to semantic `<button>` tags, adding `aria-label`s, resetting button CSS properties (e.g., `background`, `border`, `padding`), and providing `:focus-visible` indicators.
**Action:** Always check interactive icon-only elements for semantic correctness. When refactoring `<div>`s to `<button>`s, always ensure CSS properties are reset and `:focus-visible` styles are included, as well as decoupling any CSS selectors that depend on specific tags like `div.class-name`.
