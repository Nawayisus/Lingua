
## 2024-10-24 - Drop Zone Accessibility Pattern
**Learning:** Custom file drop zones need explicit click and keyboard (Enter/Space) event listeners to ensure accessibility since they lack native `button` behaviors despite having `tabindex` and `role="button"`. Must also ensure `e.target` checks prevent click loop when triggering the hidden input.
**Action:** When creating custom inputs in vanilla JS, always mirror the native interactions (keyboard support + proper aria/roles) and guard against event bubbling.

## 2024-10-24 - Dynamic Progress ARIA State
**Learning:** Progress bars created with Bootstrap need explicit dynamic JavaScript updates for their `aria-valuenow` attribute alongside the width styling to maintain screen reader accuracy.
**Action:** Always map visual progress updates (width) directly to their corresponding ARIA attributes (`aria-valuenow`).
