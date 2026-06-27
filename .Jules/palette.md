## 2024-05-18 - Copied Bootstrap Boilerplate Risks
**Learning:** Static templates often copy-paste generic Bootstrap form components (`for="exampleInputEmail1"`, `aria-describedby="emailHelp"`), causing widespread accessibility failures when `<label>` elements do not match input `id`s. Also, `onclick` handlers on `<button>` elements without `type="button"` can trigger unwanted behaviors in malformed forms.
**Action:** Always verify `for` to `id` mappings and remove dangling `aria-` attributes in copied form boilerplates. Ensure buttons have explicit types.
