
## 2026-04-30 - Form Accessibility and Correctness
**Learning:** Copied Bootstrap form boilerplate often includes mismatched `for` attributes on `<label>` elements and invalid or dangling `aria-describedby` attributes, which breaks accessibility for screen readers and makes inputs less intuitive.
**Action:** When working with forms or reviewing copied UI templates, verify that all `for` attributes accurately map to their specific input `id`s and remove any `aria-` references that point to non-existent elements.
