## 2026-02-28 - Custom Drop Zone Accessibility
**Learning:** Custom file upload drop zones (`#dropZone`) require `tabindex="0"`, `role="button"`, and explicit `click` and `keydown` (Enter/Space) event listeners in JavaScript to ensure full keyboard and mouse accessibility.
**Action:** When creating a custom interactive element that acts like a button, ensure both semantic attributes and keyboard event handlers are explicitly added.
