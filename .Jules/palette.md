## 2024-05-23 - Form Accessibility from Boilerplate
**Learning:** Copied Bootstrap boilerplate often leaves mismatched `for` and `id` attributes, invalid `aria-` references, and inappropriate input types (like single-line text for messages).
**Action:** Always map `for` attributes to correct input `id`s, remove dangling `aria-` tags, and upgrade single-line message fields to `textarea`.
