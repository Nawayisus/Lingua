## 2024-05-24 - Custom File Upload Drop Zones Accessibility

**Learning:** Custom file upload drop zones mapping to hidden `<input type="file">` elements are common patterns but often miss crucial keyboard accessibility and focus interactions. A common pitfall is adding `click` event listeners directly to the drop zone that blindly invoke `input.click()`, leading to double-trigger loops if the drop zone contains nested buttons (like an explicit "Select File" button) due to event bubbling.

**Action:** When implementing custom drop zones:
1. Make them focusable with `tabindex="0"`.
2. Assign them `role="button"` and provide an `aria-label`.
3. Add `keydown` listeners to handle 'Enter' and 'Space' keys to simulate clicks.
4. Add `focus` and `blur` listeners mapping to visual highlighting functions to provide clear keyboard focus feedback.
5. In `click` listeners, explicitly check `e.target !== hiddenInput && !e.target.closest('button')` to prevent event bubbling and double-trigger loops from nested elements.
