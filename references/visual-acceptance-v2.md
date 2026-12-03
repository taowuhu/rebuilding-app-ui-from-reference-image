# Visual acceptance evidence protocol (V2)

Read together with the existing `visual-qa-checklist.md`. The checklist says **what to inspect**; this file specifies **what evidence allows acceptance**.

## Capture record

For each checked screen, record:

```text
Page / route:
Reference image, revision and APPROVED/PROVISIONAL status:
Reference width × height:
Target viewport width × height / DPR:
Runtime target: browser / iOS / Android / mini-program:
Implementation commit (if any):
Screenshot before:
Screenshot after:
Compared by:
Date:
```

Where a platform device is unavailable, record the exact substitute and limitation. Do not treat browser-only rendering as proof of native-device fidelity.

## Defect prioritization

| Priority | Typical symptom | Required response |
| --- | --- | --- |
| P0 | Wrong screen, missing approved hero, broken nav, runtime overlay shipping | Block acceptance immediately |
| P1 | Global scale, primary hero/card geometry, unsafe overflow, wrong scene/asset | Fix before typography polish |
| P2 | Padding, crop, baseline, font size or weight drift | Fix after structure is stable |
| P3 | Small shadows, icon offsets or minor decoration | Fix last; document any waiver |

## Compare in this order

1. Reference and rendered output must be compared at an equivalent viewport. Note when scaling, browser chrome or OS bars differ.
2. Check page frame, top/bottom safe areas, hero dimensions, nav, major card boundaries and whitespace.
3. Check typography and layout stability, including long text and localization.
4. Check confirmed image identity, transparency, cropping and background treatment. No unintended doubled layer, black halo or seams.
5. Check interaction states and responsive widths. For projects with an established 390/430 contract, capture **both**. For other products, derive representative viewport widths from their target device matrix.
6. Re-capture after fixes and compare to the **same recorded reference revision** (approved or provisional).

## Numeric or image-diff aids

A pixel diff or automated visual-regression threshold is useful for finding change, but it is **not** a universal PASS threshold. Antialiasing, font rendering and intentional platform differences can create false positives. Use stable masks only for genuinely nondeterministic content and document every mask. Never use masking to hide a real regression.

## Issue ledger

```text
ID | Page | Viewport | Reference | Actual | Severity | Cause | Fix | Rechecked | Status
```

Each P0/P1 mismatch must have recheck evidence. A reviewer should be able to tell whether the mismatch was fixed or merely covered up.

## Completion gates

- `Visual`: runtime screenshot comparison executed on each required viewport and important state.
- `Design signoff`: explicit approval recorded for the reference revision, or pending when the reference is provisional.
- `Behavior`: affected interactions and routes actually exercised.
- `Build`: executable build succeeded in specified environment.
- `Assets`: approved asset paths and identities preserved or change explicitly authorized.
- `Responsive`: representative widths and safe-area/overflow conditions checked.

Report gates independently as PASS, FAIL, BLOCKED or NOT_APPLICABLE. No blanket PASS when a material gate is BLOCKED.

## Provisional reference rule (V2.1)

If the user supplied a design but did not explicitly approve it, compare the runtime UI with that **PROVISIONAL** target, and report visual QA separately from final **design signoff**. Screenshot-to-runtime parity may be verified, while stakeholder design approval remains `BLOCKED` / pending user decision. Do not block ordinary reversible coding solely because approval was unstated.
