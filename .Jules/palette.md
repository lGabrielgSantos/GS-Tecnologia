## 2024-05-18 - Bootstrap Boilerplate Accessibility Pitfalls
**Learning:** Default Bootstrap snippet copy-pasting often leads to duplicated 'for' attributes and invalid 'aria-describedby' references across distinct form fields, breaking screen reader association.
**Action:** Always verify label 'for' associations and remove dangling 'aria-' attributes when auditing copied form boilerplate.
