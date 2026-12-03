---
name: rebuilding-app-ui-from-reference-image
description: Implement, repair, or migrate a mobile/web UI from supplied screenshots, mockups, or approved designs in the existing React, Vue, HTML/CSS, or UniApp stack. Use for image-to-code, multi-screen visual parity, preserving image assets, and screen-by-screen UI regression. Do not use for idea discovery, generating new design concepts, backend-only changes, or redesigns without a chosen visual target.
metadata:
  version: "2.1.1"
---

# Rebuilding App UI From Reference Image — V2.1.1

## Goal

Turn reference images into **real, maintainable, interactive UI** while preserving confirmed visuals and functioning business behavior. Work across different app categories; do not assume pet apps, orange themes, a named demo character, or a specific navigation layout.

**Do not** use a full screenshot as the runtime UI or infer that a beautiful static page is a functioning app. A screenshot is a visual target, not a specification for backend data, permissions, device connectivity, or payment behavior.

## Decide whether to use this skill

Choose the entry mode: **new page**, **visual repair**, **framework migration**, **batch of related pages**, or **visual audit**. In an audit, do not change code unless asked.

- If the user supplied a reference but did not explicitly say it is approved, use it as the **working visual target**, mark its approval `PROVISIONAL`, and proceed with reversible UI work. Do not insist on a lengthy questionnaire.
- If several references conflict in ways that change implementation, identify the authoritative candidate and request only the blocking decision. Keep unrelated work moving.
- If the user only has an idea or requests **new** design images, use [references/design-handoff.md](references/design-handoff.md) and the separate `app-idea-to-design` workflow.
- For a backend-only fix or a requested redesign without a chosen visual target, do not activate visual-parity rules.

## Sources of truth (never conflate)

1. **Visual:** supplied/reference images, approved components, typography, color/tokens, image assets, crop boundaries.
2. **Behavior:** existing routes, state, storage, auth, API/data shapes, permissions, device logic and tests.
3. **Platform:** existing framework, build/runtime, platform restrictions, accessibility and localization rules.

**Preservation default:** smallest scoped change; never replace confirmed assets or working flows silently. No stack migration, new design system, new mock service, or broad CSS override without a need grounded in the task.

## Read-on-demand references

- **Every task:** [references/input-contract.md](references/input-contract.md) for preflight; [references/workflow-pattern.md](references/workflow-pattern.md) for implementation strategy. Reuse the [references/handoff-checklist.md](references/handoff-checklist.md) when a design handoff is supplied.
- **Two or more pages / batch:** [references/screen-contract.md](references/screen-contract.md) and [references/batch-implementation.md](references/batch-implementation.md).
- **Asset extraction, crop, transparency, art handoff:** [references/asset-contract.md](references/asset-contract.md).
- **UniApp, Vue, React migration or a platform-specific issue:** [references/framework-checks.md](references/framework-checks.md).
- **Any visual completion claim:** [references/visual-qa-checklist.md](references/visual-qa-checklist.md), [references/visual-acceptance-v2.md](references/visual-acceptance-v2.md), and [references/qa-report-template.md](references/qa-report-template.md).
- **Skill regression testing:** [references/eval-cases.md](references/eval-cases.md), then run `scripts/validate_skill.py`. Keep baseline and candidate scenarios and tool access equivalent. Static validation alone cannot prove real visual parity.

## Workflow with quality gates

### Gate 0 — Inspect before editing

Inspect the actual repository, its framework, baseline branch/commit, screen/route registry, state management, current code/assets, reference images, expected platforms and existing tests. Enumerate **protected** paths and behaviors. If there is no project available, produce a project-agnostic implementation plan rather than claiming file changes.

Reuse the handoff's screen IDs, reference revisions, viewports, states and asset IDs. Add project routes and implementation evidence to the same **reference-to-screen map**:

`Screen ID | reference + revision | route | UI state | asset IDs | source files | approval | status`

For single-page work, keep this mapping lightweight. For multiple pages, fill in the screen contract before editing. Use explicit `UNKNOWN` where evidence is missing; do not invent routes or assets.

### Gate 1 — Build a screen and interaction contract

For each screen, record structure, source-of-truth assets, user actions, navigation destinations, state/persistence needs and normal/empty/loading/error/offline/long-text states **where applicable**. Specify how to handle back navigation, scroll, safe areas and input focus. Do not add fictitious states to simple static screens.

Classify each visual region as (a) real UI, (b) independent artwork/photo, or (c) system/native element. Preserve user-provided source images; a cropped screenshot is not automatically an independent reusable asset.

**Do not code before checking** whether the design contains imagery that must be separately supplied, generated with permission, or provisionally approximated. Missing source artwork is a disclosed blocker for exact visual parity, not permission to silently redraw the brand asset.

### Gate 2 — Establish a visual contract

Record actual image size, target viewport(s), safe-area expectations, layout regions, hero crop, typography, colors, spacing and reusable components. **Measured** values and **estimated** values must be labeled differently. If the app already has approved design tokens, use them, not new ones.

For batch work, first choose a representative **anchor screen** and one contrasting secondary screen; validate shared header/navigation/cards and style tokens before applying them broadly.

### Gate 3 — Implement the requested scope

Implement a **whole usable screen**, then refine it; do not seek approval after every icon. Use real accessible controls and a coherent layout model. Prefer existing components/state contracts; changes to behavior require explicit scope and tests. Keep CSS/scoped styles local; avoid patches, duplicate hero layers, global transform scaling, or masking strips that hide structural mistakes.

For multi-screen work, develop in bounded batches (shared shell → anchor/secondary → remaining screens) while keeping the **whole user flow** intact. Do not stop after two sample screens if the user requested all pages and the full scope is feasible; use the first two as calibration, not as an artificial completion boundary.

### Gate 4 — Verify rendered visuals, then interactions

Render the **actual project UI**, capture at the same or documented equivalent viewports, compare macro layout before micro details, record mismatches, fix causes and recapture. Compare representative states as well as default view. A screenshot taken from a concept design is **not** evidence of the runtime rendering. Never claim pixel parity based only on JSX/Vue markup or compilation.

Exercise page entry/exit, navigation, buttons, form edits, save/cancel, loading/error and persistence paths where relevant; keep auth/device/API contracts intact. Verify long text, overflow and safe-area behavior. For UniApp, distinguish H5 checks from iOS, Android and mini-program checks; one platform cannot certify all others.

### Gate 5 — Run checks and inspect diff

Run existing build, typecheck, lint and tests when available. Check the diff for unrelated routes, assets, state, auth, global styles, temporary overlays and unintended third-party dependencies. Confirm intended asset paths actually resolve. Record exact checks and blockers. Do not present inability to run commands as success.

### Gate 6 — Report honestly

For each requested screen and target platform, state **PASS / FAIL / BLOCKED / NOT_APPLICABLE** with evidence. `PASS` requires actual execution; `BLOCKED` means not tested, not that the implementation necessarily failed. Report runtime visual comparison and design signoff independently. Report partial progress, unresolved mismatches, routes not tested, changed files, screenshots, commands and remaining risks. Use [references/qa-report-template.md](references/qa-report-template.md).

## Non-negotiable rejection conditions

- Static full-screen image in place of real navigation, controls, typography or responsive layout.
- Cropped screenshot parts passed off as high-quality transparent originals, editable vectors or finished PSD layers.
- Approved image/brand elements silently changed or lost during a refactor.
- Working login, permissions, device flow, payments, or state replaced by UI-only mocks.
- Incorrect or unverified cross-screen navigation while declaring "all pages complete".
- Visual QA claimed without running and capturing the actual screen; cross-platform PASS inferred from browser-only checks.
- Redesigning unrelated areas, using cover-up patches or unscoped style changes to conceal layout mismatches.

**Done means: visually checked + functionally checked + scope preserved + evidence recorded.**
