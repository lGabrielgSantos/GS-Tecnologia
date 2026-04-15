## 2024-05-24 - Form Accessibility and UX Polish
**Learning:** Copied Bootstrap boilerplate often introduces invalid `for` and `aria-describedby` attributes which breaks screen reader support. Additionally, using incorrect input types (like `type="text"` instead of `type="email"`) prevents mobile keyboards from showing email-specific layouts.
**Action:** Always verify that `for` attributes match their corresponding input `id`s, remove dangling `aria-` attributes, and use appropriate input types to trigger the correct mobile keyboard.
