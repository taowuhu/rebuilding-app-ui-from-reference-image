# Screen & interaction contract — for two or more pages

Do not infer business behavior from reference art. Start from actual routes/code when available. Map the requested scope once, then update as changes are made. Use **stable screen IDs** independent of filenames or user-visible headings.

## Required screen inventory

| Screen ID | Screenshot / approved revision | Route or entry point | Component file | User goal | Key actions | Connected screens | State examples | Assets | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| screen-home | ref-home-v3.png (example) | existing route (inspect!) | existing file (inspect!) | see status | tap feature | screen-detail | normal, offline | hero-main | TODO |

The example above is illustrative. Never add a fake `screen-home` route or filename to a real project. For single-screen work, the input contract alone can be enough.

## Interaction contract per actionable UI element

```text
Screen ID:
Control ID and visible label:
Control type (button / input / tab / link / switch / native):
On tap / edit / submit:
Target screen or action:
Data consumed / state change (if any):
Feedback (loading / error / success / disabled):
Back/cancel behavior:
Acceptance test:
```

**Required decisions:** whether a visual element is actually clickable, whether bottom tabs are global or page-local, whether a modal/drawer is in scope, which buttons have disabled states, what the empty/failed case displays, and where the back action goes.

## Traceability gate

No requested screen may be marked complete until its reference is mapped to implemented route/component(s), critical assets and key interactions. Conversely, do not invent design references or create new routes just to fill a table. Label mismatched or absent evidence `UNKNOWN/BLOCKED`. A static illustration of a button is not an implemented click action.
