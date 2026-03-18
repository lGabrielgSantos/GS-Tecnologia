## 2025-01-20 - Refactoring div toggles to button for Accessibility
**Learning:** Changing interactive div elements to button elements improves accessibility for screen readers and keyboard users, but requires resetting default browser styles (background, border, padding) and explicitly adding a :focus-visible outline.
**Action:** When replacing non-semantic elements with semantic interactive elements, ensure to add aria-label attributes and properly apply CSS resets and :focus-visible indicators to maintain design consistency and enhance keyboard navigability.
