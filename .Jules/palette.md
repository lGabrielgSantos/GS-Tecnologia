## 2024-05-24 - Fix Bootstrap Boilerplate Forms
**Learning:** Copied Bootstrap form boilerplate often includes stray invalid attributes (like `aria-describedby` referencing missing IDs) and duplicated `for` values (`exampleInputEmail1`) that break accessibility.
**Action:** When adding or modifying forms, explicitly check and correct `for` attributes to match their `<input>` IDs and remove dangling `aria-` attributes.
