# Palette's Journal

## 2024-05-18 - [Add dynamic ARIA attributes for progress bar]
**Learning:** Dynamic state indicators like progress bars must include their corresponding ARIA attributes (`aria-valuenow`, `aria-valuemin`, and `aria-valuemax`) to guarantee complete accessibility across the UX flow for screen reader users. Simply changing the CSS `width` is visually indicative but functionally invisible to assistive technologies.
**Action:** Implemented dynamic updates to `aria-valuenow` via JavaScript alongside visual updates to ensure screen reader users receive real-time progress feedback.
