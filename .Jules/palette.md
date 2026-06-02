## 2024-05-18 - Copied Bootstrap Boilerplate Forms
**Learning:** When adding or modifying forms, be cautious of copied Bootstrap boilerplate; ensure `for` attributes on `<label>` elements exactly match the corresponding input `id`s, and remove dangling or invalid `aria-` references to maintain accessibility.
**Action:** Always programmatically or manually assert that label `for` matches input `id`, and scrub unneeded `aria-` attributes (like `aria-describedby="emailHelp"`) if no such helper element exists.
