## 2024-05-16 - Copied Bootstrap boilerplate form elements
**Learning:** Copied Bootstrap form boilerplate code often lacks accurate associations between `<label>` elements and their respective `<input>` elements. Invalid dangling `aria-` references are also often present.
**Action:** When adding or modifying forms, ensure `for` attributes on `<label>` elements exactly match the corresponding input `id`s, and remove dangling or invalid `aria-` references to maintain accessibility.
