## 2024-05-20 - Application Accessibility Patterns
**Learning:** Forms in this application frequently lack programmatic association (labels miss `for` attributes) and dynamic state indicators (like progress bars) miss ARIA attributes, breaking screen reader compatibility.
**Action:** Always explicitly connect `<label>` elements to their inputs using `for` attributes and ensure dynamic states have corresponding ARIA updates (e.g., `aria-valuenow`).
