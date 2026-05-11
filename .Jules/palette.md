## 2024-05-24 - Form Field A11y and UX
**Learning:** Copied Bootstrap form boilerplates often contain invalid `for` attributes on labels and dangling `aria-describedby` references which break screen reader association, while single-line text inputs for messages lead to poor mobile typing experiences.
**Action:** Always verify that `for` attributes match input `id`s exactly, remove invalid `aria-` references, and use `<textarea>` for long text inputs and correct `type` attributes for specialized data like emails.
