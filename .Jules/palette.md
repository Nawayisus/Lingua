## 2024-04-14 - Dropzone Event Bubbling Constraints
**Learning:** When making custom div dropzones interactive via click handlers (for accessibility), explicit child buttons and hidden inputs within the dropzone can trigger endless event loops or double-triggers if bubbling isn't carefully managed.
**Action:** When adding full-area click listeners to dropzones containing buttons or file inputs, always include an explicit check (e.g. `e.target !== UI.fileInput && !e.target.closest('button')`) to stop the listener from acting on clicks originating from the inner controls.
