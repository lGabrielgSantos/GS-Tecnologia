## 2024-05-15 - Form Boilerplate Accessibility Traps
**Learning:** Found copied Bootstrap boilerplate in the contact form with missing `for`/`id` associations and dangling `aria-describedby` references, preventing screen readers and click-to-focus from working. A single-line text input was also used for multi-line message content.
**Action:** Always verify `for` attributes match input `id`s, remove invalid ARIA tags, and replace single-line `<input>`s with `<textarea>` elements for message fields.
