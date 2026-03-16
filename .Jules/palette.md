## 2024-05-18 - Custom Drop Zone Accessibility
**Learning:** When making a custom visual drop zone clickable and keyboard accessible (e.g., using `role="button"` and `tabindex="0"`), nested interactive elements like explicit buttons or hidden file inputs can trigger event bubbling. This causes double file-picker dialogues or infinite loops.
**Action:** When adding `click` listeners to wrapper drop zones, explicitly check the event target (`e.target !== hiddenInput && !e.target.closest("button")`) to prevent handling events that originated from the nested interactive controls.
