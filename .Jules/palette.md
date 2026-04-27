## 2024-05-24 - Fix Copied Form Boilerplate
**Learning:** Copied Bootstrap boilerplate often contains broken `<label>` `for` attributes and dangling `aria-describedby` references that harm accessibility and UX.
**Action:** Always verify that `<label for="id">` exactly matches the target input `id`, and remove invalid `aria-` attributes. Also ensure input types map correctly (e.g. `type="email"`) and use `<textarea>` for multi-line content.
