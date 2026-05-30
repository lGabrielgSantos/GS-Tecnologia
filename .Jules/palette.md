## 2026-05-30 - Form Accessibility and Usability
**Learning:** Forms often copy Bootstrap boilerplate without matching `for` attributes to input `id`s, breaking accessibility. Using single-line `input[type='text']` for messages degrades UX, and `onclick` buttons in forms without `type='button'` can cause unintended submissions.
**Action:** Always verify label associations (`for` == `id`), use `<textarea>` for multi-line content, and add `type='button'` to non-submit buttons in forms.
