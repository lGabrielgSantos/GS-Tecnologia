## 2024-10-25 - Form Accessibility and Micro-UX
**Learning:** Found copied Bootstrap form boilerplate with broken `for` associations, invalid `aria-describedby`, inappropriate `type="text"` for email and message, and a missing `type="button"` on the submission button.
**Action:** Fix `<label>` associations to exactly match input `id`s, remove dangling `aria-` references, use `<input type="email">` and `<textarea>` where appropriate, and ensure `onclick` buttons specify `type="button"`.
