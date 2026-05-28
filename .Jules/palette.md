## 2024-05-28 - Contact Form Refactor
**Learning:** Copied Bootstrap boilerplate can lead to mismatched `for`/`id` labels and dangling `aria-describedby` references that break accessibility. Single-line text inputs for messages and missing `type="button"` on custom submit buttons are common UX/a11y issues in static sites.
**Action:** Audit forms for precise `for`/`id` match, remove invalid `aria-` references, use `type="email"`/`<textarea>` appropriately, explicitly set button types, and verify form tags are balanced.
