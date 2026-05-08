## 2024-05-08 - Copied Form Boilerplate Hazards
**Learning:** Copied Bootstrap boilerplate forms often contain mismatched `for` attributes on labels and dangling `aria-describedby` references, breaking accessibility. Additionally, multi-line inputs shouldn't use `type="text"`.
**Action:** When adding or modifying forms, verify `for` attributes on `<label>` elements exactly match corresponding input `id`s, remove dangling `aria-` references, and ensure appropriate input types (e.g., `type="email"` for email, `<textarea>` for multi-line content).
