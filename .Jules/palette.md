## 2024-03-23 - Fix Bootstrap Form Label Boilerplate
**Learning:** Copy-pasted Bootstrap HTML templates often include default, hardcoded IDs and `for` attributes (like `exampleInputEmail1`) that break accessibility and label-clicking behavior when duplicated or left unmodified.
**Action:** Always verify that `<label for="...">` attributes strictly match the `id` of their target inputs when refactoring forms. Ensure dangling or invalid `aria-describedby` references pointing to non-existent helper text are removed.
