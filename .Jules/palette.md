## 2024-05-24 - Form Accessibility with Bootstrap
**Learning:** Copied Bootstrap boilerplate often introduces invalid aria attributes (like `aria-describedby="emailHelp"`) and mismatched label connections, leading to broken assistive technology associations.
**Action:** Always verify and sanitize HTML templates by removing dangling ARIA references and ensuring `<label for>` precisely matches input IDs when adopting CSS frameworks.
