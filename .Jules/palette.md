## 2024-06-17 - Fix Copied Form Boilerplate
**Learning:** Copied Bootstrap boilerplate often contains mismatched `for` attributes, dangling `aria-describedby` references, and uses single-line text inputs for messages, which heavily harms accessibility and UX.
**Action:** Always verify label `for` attributes exactly match input `id`s, remove dangling `aria-` attributes, use `<input type="email">` for email, replace multi-line text inputs with `<textarea>`, and add `type="button"` to elements triggering JS via onclick.
