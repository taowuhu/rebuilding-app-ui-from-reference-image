# Handoff from idea, product brief and image design

This skill does **not** design a new app from scratch. It starts at **supplied/approved visual target → working UI**. A user-supplied but not explicitly approved reference can support a reversible `PROVISIONAL` implementation; it does not establish final design signoff. A requester with only an idea should be guided through a separate product-to-design workflow, then return with a usable handoff. This route is not a reason to ask a dozen questions at once.

## Minimum upstream process

1. **Problem and user:** What recurring job/problem should the app solve? Who actually has it? What evidence exists? What would users do without this app?
2. **MVP boundary:** Identify the single core flow, success criterion and what must be omitted; distinguish real hardware/backend features from demos or mocks.
3. **Information architecture:** Main tabs, secondary pages, states, role/permission boundaries and first-task user journey.
4. **Wireframes before polish:** Low-fidelity structure, actions, copy and navigation; do not generate dozens of beautiful pages around an unverified flow.
5. **Visual direction:** Brand attributes, typography, colors, accessibility/contrast, references and differentiation from competitors.
6. **Artwork plan:** Decide which elements genuinely need rendered imagery (hero, scene, character, product render) and which must remain editable UI (cards, text, inputs, buttons).
7. **High-fidelity reference:** Generate/assemble and approve one representative core screen, then create a reusable component/token system for related screens.
8. **Handoff:** Use the [shared checklist](handoff-checklist.md) for screen IDs, reference revisions and status, viewports, states, asset IDs and acceptance. Supply an available reference when requesting implementation. Record pending design signoff separately.

## Illustration and AI-image brief

For each required image asset, specify:

```text
Asset ID / role:
Usage page / UI layer:
Subject and scene:
Style and brand constraints:
Required aspect ratio / output pixel dimensions:
Background: opaque / transparent:
Composition, safe-crop zone, and negative space for UI:
Continuity references / character identity rules:
Must include / must exclude:
Copyright/brand ownership and origin:
Approval version / filename:
```

Do not rely on AI-generated text/icons for final interaction controls. Generate scene/character/background layers independently when compositing or animation will be required. Check real transparency rather than assuming white/black backgrounds are transparent. Do not remove or replace approved assets during later code migration.

## Upstream design Skill

[`app-idea-to-design`](https://github.com/taowuhu/app-idea-to-design) (installed separately): an idea-to-brief-to-wireframe-to-visual-assets-to-approved-screen skill. Outputs become the inputs of `rebuilding-app-ui-from-reference-image`. Keep user research, commercial validation and actual image creation grounded in available tools and user approval.

## Example: a pet-care app

- Pet-care concept → define owner, safety needs and daily task.
- Flows → home, location/safety, device, family, dress-up, settings.
- Artwork → approved pet hero, collar artwork, scene backgrounds, isolated transparent assets where needed.
- UI → real cards, notifications, tabs and buttons implemented from approved screens.
- Handoff → visual reference and asset inventory remain authoritative during React-to-UniApp migration.

Do not turn demo pet names, mocked device capabilities or unverified hardware integration into permanent product requirements.
