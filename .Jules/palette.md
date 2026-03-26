## 2024-05-24 - Semantic Button Replacement for Mobile Menu
**Learning:** Replaced non-semantic `<div>` elements acting as mobile menu toggles (`.icon-menu`, `.icon-close`) with `<button>` elements. Ensured accessibility by adding Portuguese `aria-label` attributes ('Abrir menu', 'Fechar menu') and a custom `:focus-visible` state.
**Action:** Always replace interactive `<div>` elements with semantic `<button>` tags, completely reset their default CSS styles (background, border, padding, appearance), and add appropriate `aria-label`s and focus indicators for screen reader and keyboard users.
