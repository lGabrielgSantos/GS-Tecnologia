## 2024-04-18 - Avoid copied Bootstrap boilerplate in forms
**Learning:** Copied Bootstrap boilerplate often includes redundant or inaccurate `aria-describedby` elements (like `emailHelp`) and mismatched `for` attributes on labels (like `exampleInputEmail1`), which compromises accessibility and screen-reader effectiveness.
**Action:** Always verify that `for` attributes on labels exactly match the corresponding input `id`s and remove any dangling or invalid `aria-` references when refactoring forms for micro-UX improvements.
