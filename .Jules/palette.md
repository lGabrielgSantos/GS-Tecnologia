## 2024-05-14 - Fix Copied Form Boilerplate
**Learning:** Copying Bootstrap form boilerplate often results in mismatched `for` attributes and dangling `aria-` references, breaking form accessibility.
**Action:** Ensure `for` attributes on `<label>` elements perfectly match their corresponding `<input>` or `<textarea>` `id`s, and remove invalid `aria-` attributes when pasting boilerplate.
