## 2026-05-21 - Progress Bar ARIA Updates
**Learning:** Dynamic state indicators (like progress bars) must dynamically update their `aria-valuenow` attribute via JavaScript alongside their visual styling, and form inputs must be programmatically associated with `for` labels to ensure screen reader accessibility.
**Action:** Always include `aria-valuenow`, `aria-valuemin`, and `aria-valuemax` on progress bars and update them in JavaScript rendering functions. Always connect `<label>` elements to inputs via `for`.
