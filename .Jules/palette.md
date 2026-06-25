## 2024-05-18 - Copy-Pasted Boilerplate Hazards
**Learning:** Bootstrap form boilerplates often leave dangling `aria-describedby` attributes and misaligned `label for` attributes when copied directly, hurting accessibility. Additionally, relying on `type="text"` for all inputs ignores mobile keyboard optimizations.
**Action:** Always verify `for` attributes strictly equal their corresponding `id`s, use `type="email"` for email inputs, use `<textarea>` for messages, and remove unused `aria-` references.
