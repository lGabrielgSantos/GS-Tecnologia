## 2024-07-02 - Form Label and Input Type Accessibility
**Learning:** In `contato.html`, all form labels incorrectly shared the same `for="exampleInputEmail1"` attribute, breaking screen reader association and click-to-focus behavior. Additionally, fields meant for emails and multi-line messages used generic `type="text"` inputs.
**Action:** Always ensure `for` attributes exactly match their corresponding input `id`s, use semantic input types (like `type="email"`), and utilize `<textarea>` for message bodies to improve mobile keyboard context and accessibility.
