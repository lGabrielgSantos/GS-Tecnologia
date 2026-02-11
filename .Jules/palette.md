## 2024-05-22 - Replacing Interactive Divs with Buttons
**Learning:** The application uses `div` elements for interactive toggles (menu open/close), which lack keyboard accessibility and screen reader semantics.
**Action:** Replace such `div`s with `<button type="button">` and add `aria-label`s. Ensure to reset button styles (`background`, `border`, `padding`) in CSS to maintain visual fidelity.
