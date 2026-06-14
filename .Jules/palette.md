## 2024-05-15 - Fix Copied Bootstrap Forms
**Learning:** Copied Bootstrap boilerplate often leaves incorrect `for` attributes and dangling `aria-` references that break accessibility. Also, single-line inputs are wrongly used for multi-line message fields.
**Action:** Always verify that `for` attributes on `<label>` elements exactly match the corresponding input `id`s, remove invalid `aria-` references, and replace `<input type="text">` with `<textarea>` for messages.
