## 2024-05-22 - Form Boilerplate Cleanup
**Learning:** Copied Bootstrap form boilerplate often includes mismatched `for`/`id` pairs and dangling `aria-describedby` attributes without corresponding help text elements. Single-line `<input type="text">` are also incorrectly used for multi-line messages and emails.
**Action:** Always verify `for` attributes exactly match `id` attributes when refactoring forms. Ensure `type="email"` is used for email fields to trigger correct mobile keyboards, remove invalid `aria-` attributes, and use `<textarea>` for message inputs.
