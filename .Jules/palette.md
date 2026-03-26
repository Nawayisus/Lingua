## 2024-03-25 - Custom File Drop Zone Accessibility
**Learning:** When making a custom div drop zone keyboard accessible and clickable (especially since it wraps an input type=file and a button), adding a naive click listener to the container will cause a double-trigger infinite loop when clicking the nested elements if not properly handled.
**Action:** Always add `e.target !== [hiddenInput] && !e.target.closest('button')` to click listeners on interactive container elements that wrap interactive child elements.
