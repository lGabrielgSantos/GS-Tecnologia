## 2024-05-23 - Form Accessibility and UX Fixes
**Learning:** Mismatched `for` attributes on labels break screen reader support and click-to-focus. Using single-line text inputs for messages degrades user experience, and missing `type="email"` prevents mobile devices from showing the correct keyboard.
**Action:** Ensure `for` attributes match input `id`s exactly. Use `<textarea>` for multi-line inputs and `type="email"` for email inputs. Add `type="button"` to buttons triggering JS.
