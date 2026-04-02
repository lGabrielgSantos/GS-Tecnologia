## 2024-04-02 - Fix Copied Bootstrap Form Boilerplate
**Learning:** Forms copied from Bootstrap documentation often contain mismatched `for` attributes (like `exampleInputEmail1`) and non-existent `aria-describedby` IDs (like `emailHelp`), which breaks screen reader support. Also, input types need to be adjusted (`text` to `email`) for better mobile keyboards and validation.
**Action:** When inspecting forms, check that `<label>` `for` attributes match the corresponding input `id`s exactly, remove any invalid `aria-` references, and ensure appropriate `type` attributes are used.
