## 2024-05-18 - Custom Dropzones Event Bubbling
**Learning:** In this application, explicitly nesting a button inside a custom dropzone without standard click event listeners caused issues where the clickable area was only the button, not the entire zone. Furthermore, missing `tabindex` prevented keyboard navigation entirely.
**Action:** When implementing custom dropzones, always add `tabindex="0"`, `role="button"`, and explicit `click`/`keydown` handlers to the container while checking event targets to prevent bubbling loops from inner elements.

## 2024-05-18 - Dynamic Progress Bar Announcements
**Learning:** Status text updates and progress bar fills in the frontend translation logic were entirely invisible to screen readers because the container lacked live region attributes.
**Action:** Always add `aria-live="polite"` to status update containers and dynamically update `aria-valuenow` on progress bars via JavaScript alongside style width changes.
