## 2025-02-17 - Button Semantic Conversion
**Learning:** Found interactive `div` elements used as buttons (e.g., menu toggles) relying on global CSS classes.
**Action:** When converting `div` to `button` for accessibility:
1.  Explicitly reset `background`, `border`, `padding`, and `font` properties to prevent default button styling from clashing with existing icon font styles.
2.  Check for CSS selectors that target specific tags (e.g., `div.icon-close`) and update them to be tag-agnostic (e.g., `.icon-close`) or target the new tag.
3.  Ensure `aria-label` is added for icon-only buttons.
