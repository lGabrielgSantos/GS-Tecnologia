## 2024-05-18 - Form Accessibility and UX Improvements
**Learning:** Copied Bootstrap boilerplate can result in mismatched `for` attributes on labels and dangling `aria-describedby` references. Also, single-line text inputs are often mistakenly used for multi-line content like messages, and email inputs use `type="text"`, which degrades mobile UX.
**Action:** Always verify that `for` attributes match input `id`s exactly, remove invalid ARIA references, ensure `type="email"` is used for emails to trigger correct mobile keyboards, and use `<textarea>` for message fields.
