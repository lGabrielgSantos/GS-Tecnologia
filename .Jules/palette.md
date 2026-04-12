## 2024-04-12 - Form Accessibility & Copied Boilerplate Fix
**Learning:** Copied Bootstrap boilerplate often contains broken form associations (e.g., `<label for="exampleInputEmail1">` used for all inputs) and invalid `aria-` attributes, which ruins screen reader experience and click-to-focus behavior.
**Action:** When working with forms, always explicitly ensure `for` attributes on labels exactly match their corresponding input `id`s, remove dangling `aria-` attributes, and set appropriate input types (e.g., `type="email"`).
