
## 2026-03-17 - False Positives in Focus State Review
**Learning:** Reviewers may misinterpret intentional `:focus-visible` outlines as unstyled native button borders in visual regression screenshots if only the focused state is provided.
**Action:** When validating UI refactoring (e.g., replacing `div` with `button`), always capture and present screenshots of *both* the unfocused and focused states to prevent false positives during code review.
