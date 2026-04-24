## 2026-04-24 - Fix form boilerplate
**Learning:** Found repetitive and incorrect `for` and `aria-describedby` boilerplate attributes on forms potentially leading to confusion for screen readers or accessibility tools.
**Action:** When working on forms, ensure that the `for` attributes exactly match the `id` of their target elements and remove irrelevant or dangling `aria-` tags.