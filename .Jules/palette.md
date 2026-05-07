## 2026-05-07 - Fix Copied Bootstrap Boilerplate Form
**Learning:** When adding or modifying forms, be cautious of copied Bootstrap boilerplate; ensure `for` attributes on `<label>` elements exactly match the corresponding input `id`s, and remove dangling or invalid `aria-` references to maintain accessibility. Multi-line inputs need textareas.
**Action:** Always verify form fields match IDs, types are correct (email for mobile keyboard), and use textareas over inputs for long text.
