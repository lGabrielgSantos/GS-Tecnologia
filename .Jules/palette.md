## 2025-04-21 - Fix Copied Bootstrap Form Boilerplate
**Learning:** This app's form components contain copied Bootstrap boilerplate with mismatched `for` attributes and dangling `aria-describedby` references, which break accessibility for screen readers and input-label association.
**Action:** Always check `for` attributes on `<label>` elements to ensure they exactly match the corresponding input `id`s, and remove dangling or invalid `aria-` references to maintain accessibility.
