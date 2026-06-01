## 2026-06-01 - Form Accessibility Details
**Learning:** Found cases of copied Bootstrap boilerplate that caused missing 'for' matching to input IDs, and invalid 'aria-describedby' references inside HTML forms. Also, buttons lacking explicit types cause implicit submission.
**Action:** When working on form UX refactoring, strictly ensure 'for' attributes directly map to correctly matching input 'id' fields. Make sure to remove any dangling non-existent 'aria-' elements, and explicitly set 'type="button"' to prevent unintended form submissions.
