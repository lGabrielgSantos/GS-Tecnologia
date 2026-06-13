## 2026-06-13 - Form UX and Accessibility in Bootstrap Boilerplate
**Learning:** Found copied Bootstrap boilerplate causing severe accessibility issues: labels with mismatched 'for' attributes (all set to 'exampleInputEmail1'), invalid 'aria-describedby' references, and single-line 'type="text"' inputs used for multi-line messages and emails.
**Action:** Ensure 'for' attributes on <label> elements exactly match the corresponding input ids, remove dangling aria-references, and replace multi-line <input> fields with <textarea> elements.
