## 2024-07-08 - Fixed Contact Form Labels and Input Types
**Learning:** Found an issue where the form labels had identical `for` attributes pointing to an unexisting ID, and inputs lacked proper semantic types. Email fields were plain text, and message fields lacked textarea input type, harming multi-line message UX.
**Action:** Always ensure each form input has a unique ID correctly mapped to its `label`'s `for` attribute and use proper HTML5 input types.
