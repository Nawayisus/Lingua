## 2024-05-24 - Drop Zones Need Keyboard Support
**Learning:** Custom file upload drop zones (`#dropZone`) are inaccessible to keyboard and screen reader users out-of-the-box. Users can't focus them to hit "Enter" or "Space" to trigger the file picker.
**Action:** When implementing custom drop zones in this design system, always add `tabindex="0"`, `role="button"`, and explicit `click`/`keydown` listeners. Ensure the click listener has bubbling prevention (`e.target !== [hiddenInput] && !e.target.closest('button')`) to avoid double-trigger loops with internal nested elements.
