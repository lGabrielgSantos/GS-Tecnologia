## 2026-06-11 - Correcting Copied Bootstrap Boilerplate Forms
**Learning:** Copied Bootstrap form snippets often contain duplicated `for` attributes and dangling `aria-describedby` references, which break screen reader compatibility and click-to-focus behavior.
**Action:** Always manually audit `for` attributes on `<label>` elements to ensure they exactly match the corresponding input `id`s, remove invalid `aria-` references, and ensure appropriate input types (e.g., `email`, `textarea`) are used.
