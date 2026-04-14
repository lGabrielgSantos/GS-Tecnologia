## 2026-04-14 - Fix copied Bootstrap form accessibility boilerplate
**Learning:** When copying Bootstrap form boilerplate, it's common to accidentally copy dummy attributes like `for="exampleInputEmail1"` and `aria-describedby="emailHelp"` without updating them to match the actual input fields and helper texts.
**Action:** Always verify that `for` attributes on `<label>` elements exactly match the corresponding input `id`s, and remove or update dangling `aria-` references to maintain accessibility.
