## 2024-05-24 - Form Accessibility
**Learning:** Copied Bootstrap boilerplate often contains mismatched `for` and `id` attributes, and dangling `aria-describedby` references. Single-line inputs are also sometimes incorrectly used for multiline messages.
**Action:** Always verify label `for` attributes match input `id`s exactly, replace text inputs with textareas for multiline content, and remove invalid `aria-` references.
