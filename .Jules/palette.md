## 2024-05-23 - Broken Form Labels Pattern
**Learning:** Found multiple form inputs with `label for="exampleInputEmail1"` copied from Bootstrap examples, causing broken accessibility and click targets.
**Action:** When auditing forms in this codebase, always verify `for`/`id` matching as it seems to be a recurring copy-paste error.
