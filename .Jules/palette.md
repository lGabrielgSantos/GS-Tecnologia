## 2024-05-24 - Fix Form Associations and Inputs
**Learning:** Copied Bootstrap boilerplate often includes disconnected `for` attributes and unassociated `aria-describedby` references. Also, `type="text"` is commonly (and incorrectly) used for email and message inputs.
**Action:** Ensure `for` attributes on labels match their corresponding input `id`s, remove dangling `aria-` attributes, and use appropriate input types (`email`, `<textarea>`) to improve accessibility and provide native mobile keyboard support.
