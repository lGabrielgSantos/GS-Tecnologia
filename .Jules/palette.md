## 2024-03-20 - Copied Bootstrap Form Boilerplate
**Learning:** Legacy projects often contain copy-pasted Bootstrap boilerplate with mismatched `for` and `id` attributes (e.g., `for="exampleInputEmail1"`) and invalid `aria-describedby` references that break screen reader support and hit areas.
**Action:** Always verify that `<label for="...">` exact matches its target input's `id`, and remove dangling `aria-` references when the corresponding help text element doesn't exist.
