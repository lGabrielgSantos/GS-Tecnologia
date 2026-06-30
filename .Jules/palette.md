## 2024-07-01 - Boilerplate Copypasta
**Learning:** Copied Bootstrap boilerplate forms often contain mismatching `for` and `id` attributes, as well as dangling `aria-describedby` references to non-existent helper text elements. Multi-line inputs are sometimes mistakenly left as single-line `<input type="text">` elements.
**Action:** Always verify that `for` attributes exactly match `id` inputs, update input types appropriately (e.g., `type="email"`), upgrade multi-line text fields to `<textarea>`, and scrub invalid `aria-` references to maintain accessibility.
