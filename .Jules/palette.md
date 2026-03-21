## 2024-05-18 - Fix form label accessibility
**Learning:** Forms may contain incorrectly copied Bootstrap default classes and labels, leaving `for` attributes pointing to non-existent ids, which causes accessibility issues and screen reader confusing. Mismatched attributes like `aria-describedby` might also be copied over.
**Action:** Always verify that `for` attributes on `label`s exactly match the corresponding input `id`s, and remove invalid `aria-` references when copying boilerplate HTML code.
