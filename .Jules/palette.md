## 2024-05-24 - Bootstrap Form Boilerplate Hazards
**Learning:** Copied Bootstrap boilerplate forms often contain mismatched `for` attributes on labels and dangling `aria-describedby` attributes (like `emailHelp`), which break screen reader associations and degrade accessibility.
**Action:** Always verify that `for` attributes exactly match their corresponding input `id`s and remove any invalid or unused `aria-` attributes when implementing or refactoring forms.
