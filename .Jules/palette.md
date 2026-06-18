## 2024-05-24 - Fixed Bootstrap boilerplate in contact form
**Learning:** When using Bootstrap boilerplate for forms, the `for` attributes and `aria-describedby` references are often left with placeholder values (like `exampleInputEmail1` and `emailHelp`), which breaks accessibility. Also, multiline inputs are sometimes mistakenly left as `type="text"` instead of `<textarea>`.
**Action:** Always verify `for` attributes match input `id`s, remove dangling `aria-` references, match input types to data, and ensure buttons with JS onclick handlers have `type="button"`.
