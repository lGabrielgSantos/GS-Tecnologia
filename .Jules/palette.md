## 2024-05-18 - Bootstrap Form Boilerplate
**Learning:** Copied Bootstrap boilerplate often contains mismatched `for` attributes on `<label>` elements and dangling `aria-` references, which degrades accessibility.
**Action:** Always verify that `for` attributes strictly equal the corresponding input `id`s, and remove invalid `aria-` attributes when implementing forms.
