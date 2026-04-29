## 2024-05-15 - Copied Bootstrap boilerplate form accessibility issues
**Learning:** Copied Bootstrap boilerplate often has unlinked labels (all labels using `for="exampleInputEmail1"`), missing aria elements, and uses the default `type="text"` for emails instead of semantic types triggering native validation and custom mobile keyboards. Furthermore, `<input type="text">` are used for multi-line inputs instead of `<textarea>`.
**Action:** Always verify that `for` matches `id`, update `type` according to content, use `<textarea>` for messages, and remove unused/dangling aria- attributes.
