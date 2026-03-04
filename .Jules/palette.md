## 2024-05-24 - Accessible Drag-and-Drop Zones
**Learning:** Generic `div` elements used as drop zones (`#dropZone`) require explicit ARIA attributes (`role="button"`, `tabindex="0"`, `aria-label`) and custom JavaScript event listeners for `click` and `keydown` (Enter/Space) to be fully keyboard and screen-reader accessible. It's critical to ensure event handlers don't create loops when interacting with child elements like hidden inputs or explicit buttons inside the drop zone.
**Action:** When creating custom interactive elements from non-interactive tags (`div`, `span`), always pair `role` and `tabindex` with corresponding JS event listeners to ensure parity with native interactive elements.

## 2024-05-24 - Dynamic Status Updates for Screen Readers
**Learning:** Dynamically updating text (like a processing status) needs `aria-live="polite"` on its container for screen readers to announce changes. Progress bars also require dynamic updates to their `aria-valuenow` attribute via JavaScript to maintain accessibility during asynchronous operations.
**Action:** Always include `aria-live` on containers whose text changes dynamically and remember to sync ARIA state attributes in JS state update functions.
