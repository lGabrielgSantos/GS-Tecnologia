## 2024-05-19 - Refactoring Icon Buttons
**Learning:** This codebase uses `div` elements for clickable icons (e.g., `div.icon-menu`) and targets them specifically with tag names in CSS (e.g., `nav.show div.icon-close`).
**Action:** When refactoring to `button`, ensure to:
1. Update CSS selectors to be tag-agnostic (e.g., change `div.icon-close` to `.icon-close` or `button.icon-close`).
2. Explicitly reset button styles (`background: transparent`, `border: none`, `padding: 0`) to match the previous `div` appearance.
