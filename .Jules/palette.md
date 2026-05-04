## 2024-05-04 - Accessible Forms with Proper Labels
**Learning:** When adding or modifying forms, be cautious of copied Bootstrap boilerplate; ensure `for` attributes on `<label>` elements exactly match the corresponding input `id`s, and remove dangling or invalid `aria-` references to maintain accessibility.
**Action:** Always check that `label` `for` matches the input `id` and clean up `aria-describedby` when not needed.
