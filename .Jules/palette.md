## 2026-03-07 - Accessible Custom Drop Zones
**Learning:** Custom file upload drop zones require `tabindex="0"`, `role="button"`, and explicit `click` and `keydown` (Enter/Space) event listeners to ensure full accessibility for screen readers and keyboard users.
**Action:** When implementing a custom file drop zone, always ensure it is focusable, has a semantic role, and supports keyboard activation in addition to drag-and-drop and mouse clicks.
