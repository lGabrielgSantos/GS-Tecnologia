## 2024-05-18 - Form Accessibility and Interaction Polish
**Learning:** Using incorrect generic `for` attributes on form labels breaks screen reader associations and prevents click-to-focus functionality, reducing form accessibility. Additionally, multi-line inputs using `<input type="text">` provide a poor mobile experience.
**Action:** Always ensure the `for` attribute strictly matches the corresponding input's `id` and replace single-line inputs with `<textarea>` for messages. Add `type="button"` to buttons executing custom javascript.
