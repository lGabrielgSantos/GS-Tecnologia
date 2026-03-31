## 2026-03-31 - Form Accessibility and Copied Boilerplate
**Learning:** The contact form in this app contained copied Bootstrap boilerplate with incorrect `for` attributes and dangling `aria-describedby` references, breaking screen reader association and label-click focus.
**Action:** When auditing or modifying forms, explicitly verify that all `for` attributes match input `id`s, correct input types (e.g., `type="email"`), and remove invalid `aria-` references to ensure robust accessibility.
