## 2024-04-09 - Form Accessibility Boilerplate
**Learning:** Copy-pasted Bootstrap boilerplate in static HTML sites often leaves `for` attributes on labels disconnected from their input IDs, and contains orphaned `aria-describedby` attributes referencing non-existent helper text elements. This breaks screen reader association.
**Action:** When inspecting forms for accessibility, always cross-reference `for` attributes with input `id` attributes and verify the existence of elements referenced by `aria-*` tags.
