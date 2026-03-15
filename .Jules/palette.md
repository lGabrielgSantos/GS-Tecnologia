## 2026-03-15 - Semantic Button Focus Indicators
**Learning:** In Playwright Chromium, explicitly triggering and visually verifying the `:focus-visible` pseudo-class requires simulating keyboard navigation (e.g., `page.keyboard.press('Tab')`) rather than solely relying on `locator.focus()`.
**Action:** Use keyboard simulation to accurately capture focused states for verification screenshots.
