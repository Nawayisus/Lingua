## 2024-05-28 - Preventing Double-Triggering in Custom Drop Zones
**Learning:** When making a custom file upload drop zone keyboard accessible (e.g., adding `tabindex="0"`, `role="button"`, and explicit `click`/`keydown` listeners), any explicit nested buttons inside the dropzone can cause event bubbling loops that double-trigger the hidden file input.
**Action:** Always check `e.target !== [hiddenInput] && !e.target.closest('button')` within the custom click listener of the drop zone container to ensure clicks on native buttons don't fire the handler again.
