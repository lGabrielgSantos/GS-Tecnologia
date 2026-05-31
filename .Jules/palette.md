## 2024-05-31 - Form Boilerplate and ARIA References
**Learning:** Copied Bootstrap form boilerplate often includes mismatched `for` attributes on labels and dangling `aria-describedby` references that degrade accessibility. Single-line text inputs are often mistakenly used for multiline messages, and buttons lack explicitly defined types.
**Action:** Always verify `for` and `id` mapping in forms, remove unused ARIA properties, use semantic HTML tags (`<textarea>` vs `<input type="text">`), and explicitly declare `type="button"` for custom JS handler buttons.
