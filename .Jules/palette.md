## 2024-05-24 - Explicit Form Label Association
**Learning:** Forms in this app were found to rely on visual proximity rather than programmatic association, placing `<label>` immediately before `<select>` without explicit `for` attributes connecting to `id`.
**Action:** Always verify that `<label>` elements have explicit `for` attributes pointing to their corresponding input `id`s when modifying or adding forms to ensure full accessibility for screen readers and improve tap target areas.
