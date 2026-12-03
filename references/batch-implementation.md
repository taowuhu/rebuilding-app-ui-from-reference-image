# Whole-page, multi-screen implementation strategy

The user may request **an entire App UI** rather than incremental icon-by-icon approvals. Work in batches internally while showing the user coherent outcomes. Batch sizing depends on app complexity, not an arbitrary two-page cap.

## Batch sequence

1. **Audit and map:** enumerate every requested image, screen ID, actual route, artwork, cross-screen navigation and protected behavior.
2. **Anchor calibration:** implement one representative high-visual-density page and one contrasting secondary page. Compare both before locking shared tokens/components.
3. **Shared shell:** establish app-level typography, headers, safe areas, tabs, card styles and reusable component primitives without globally distorting unrelated routes.
4. **Remaining screens:** complete the full requested page set, using bounded logical groups. Reuse components; keep scoped differences where the reference calls for them.
5. **End-to-end navigation:** traverse at least one complete user journey and confirm every key interaction reaches the right destination.
6. **Cross-screen QA:** review shared elements on every requested page and check per-screen differences at the specified viewports and states.

## Change discipline

- Take a baseline/commit when available; report when absent.
- Keep visual requirements separate from state/API/permission requirements.
- For migration, compare old and new rendered results, **not** just class names or test outputs.
- Avoid incomplete "looks good" signoff: a single perfect Home screenshot does not mean the rest of the app is complete.
- Keep completed/signed-off pages frozen unless the next change explicitly requires them.
- For a conflict between a new global component and an approved exception screen, respect the approved exception and note the divergence.

## Page progress statuses

`NOT_STARTED → IN_PROGRESS → IMPLEMENTED → RENDER_VERIFIED → INTERACTION_VERIFIED → ACCEPTED`

`IMPLEMENTED` is not `ACCEPTED`. If the browser/device cannot run, report `IMPLEMENTED / visual BLOCKED` instead of upgrading status. A page with known broken required interactions is not accepted.

## Scope changes

When the user requests a substantial new feature while visual-parity work is underway, treat it as a separate scoped change, protect approved visuals and test both. A request to modify one screen must not silently redesign the others.
