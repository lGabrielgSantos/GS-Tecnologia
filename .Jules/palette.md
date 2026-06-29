## 2024-07-02 - Form Boilerplate Pitfalls
**Learning:** Copied Bootstrap form boilerplate often carries misconfigured 'for' and 'aria-describedby' attributes that completely break accessibility. Single-line inputs for messages also result in poor mobile UX.
**Action:** Always map 'for' attributes strictly to input 'id's, strip unused 'aria-' tags, use type='email' for emails, and use <textarea> for multi-line inputs.
