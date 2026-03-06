## 2026-03-06 - Custom File Upload Drop Zone Accessibility
**Learning:** Custom file upload drop zones require manual implementation of keyboard focus, interactive roles, and specific ARIA attributes since they rely on hiding the native file input.
**Action:** Add tabindex="0", role="button", aria-label, and explicit click and keydown event listeners to ensure custom drop zones are fully keyboard and screen-reader accessible.
