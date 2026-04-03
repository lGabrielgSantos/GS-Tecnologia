## 2024-05-18 - Form Accessibility Boilerplate Cleanup
**Learning:** Copy-pasted boilerplate (e.g. Bootstrap form templates) often includes mismatched `for` attributes on `<label>` elements or invalid dangling `aria-` references (like `aria-describedby`), which completely break screen reader associations.
**Action:** Always verify that `for` attributes perfectly match their corresponding input `id`s, and ensure that any `aria-describedby` references actually point to valid help text elements in the DOM. Remove invalid attributes to maintain accessibility.
