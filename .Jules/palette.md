## 2024-05-15 - Form Boilerplate Pitfalls
**Learning:** Copying Bootstrap form boilerplate often leads to mismatched `for` and `id` attributes, breaking screen reader associations. Additionally, using standard text inputs for multi-line messages provides poor mobile UX.
**Action:** When auditing or implementing forms, always explicitly verify that `<label for="...">` strictly matches the associated `<input id="...">`, and ensure input types (e.g., `type="email"`, `<textarea>`) match their intended data for correct mobile keyboard triggering and basic validation.
