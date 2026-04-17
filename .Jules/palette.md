## 2024-05-15 - Form Accessibility with Bootstrap Boilerplate
**Learning:** Copied Bootstrap boilerplate can contain generic `for` attributes and dangling `aria-describedby` references that don't map to real inputs, leading to poor form accessibility.
**Action:** When working with copied UI code, always ensure `for` attributes on `<label>` elements perfectly match the `id` of their corresponding inputs, and remove invalid `aria-` references.
