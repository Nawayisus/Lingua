## 2024-05-22 - Accessible Drop Zones
**Learning:** Custom file upload drop zones (e.g., `#dropZone`) are often inaccessible to keyboard users. Simply adding `onclick` to a nested button is insufficient.
**Action:** Always add `tabindex="0"`, `role="button"` to the container, and bind `click` and `keydown` (Enter/Space) listeners to trigger the hidden file input. Use `<span>` instead of nested `<button>` to avoid invalid HTML.
