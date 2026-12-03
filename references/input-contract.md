# Input and scope contract

Read this at task entry. This is a decision checklist, **not** a lengthy form to present to the user. Reuse fields from the [shared handoff checklist](handoff-checklist.md) when supplied. Infer what is already observable and ask only for a genuinely blocking unknown. Mark remaining uncertainty instead of inventing data.

## Minimum inputs for a parity claim

| Field | Description | If missing |
| --- | --- | --- |
| Objective and mode | Rebuild / repair / migrate / audit | Infer from request; state classification |
| Visual target | Supplied screenshot, design file, revision, or versioned page (approved or provisional) | No screenshot-parity claim; use design handoff |
| Target implementation | Repository, target page and framework | Inspect available project; avoid fake code paths |
| Dimensions | Image size; tested target viewports; safe-area assumptions | Mark assumptions and verify with actual renders |
| Assets | Confirmed hero/background, icons, logos, image sources | Inventory first; do not replace blindly |
| Change boundary | Which pages, interactions and data can change | Default: smallest scoped modification |
| Acceptance evidence | Actual render/screenshots and runtime checks | Do not report PASS without this evidence |

## Recommended artifact names

- `design/reference-index.md`: page ID, approved source and revision.
- `design/asset-manifest.md`: name, purpose, file path, approval, dimensions, transparency, licensing and checksum when known.
- `qa/visual-comparison.md`: reference vs render, viewport, issues and evidence.
- `qa/regression-report.md`: changed files, tested flows, commands and results.

These are **suggested** project artifacts, not claims that existing files already exist. Respect the repository's conventions before adding them.

## Preflight logic

1. A **design exists and is approved** → enter reference-to-code workflow; it is eligible for final design signoff once visual and behavior QA pass.
2. A design is **supplied but approval is unstated** → use it as a `PROVISIONAL` working visual target; proceed with reversible UI implementation and verification. Do not equate implementation parity with stakeholder approval.
3. User has **idea only** → route to `design-handoff.md` and a separate product/design workflow.
4. Existing UI is approved but business logic is failing → solve behavior issues in the appropriate engineering workflow, not by changing visuals.
5. Multiple references conflict → document priority and ask only when deciding would change the finished product materially.

## Acceptance status vocabulary

- `PASS`: check was executed and passed with reproducible evidence.
- `FAIL`: check was executed and violated criteria.
- `BLOCKED`: check was not executable, reference missing or required dependency inaccessible.
- `NOT_APPLICABLE`: explicitly out of scope with rationale.

A source-level audit alone cannot certify runtime or visual PASS.
