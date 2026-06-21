## 2024-06-21 - Invalid Bootstrap Boilerplate in Forms
**Learning:** The app's forms contain copied Bootstrap boilerplate with misconfigured `<label for="exampleInputEmail1">` and invalid `aria-describedby` attributes across all inputs, breaking accessibility.
**Action:** When adding or modifying forms, ensure `for` attributes on `<label>` elements exactly match the corresponding input `id`s, and remove dangling or invalid `aria-` references to maintain accessibility.
