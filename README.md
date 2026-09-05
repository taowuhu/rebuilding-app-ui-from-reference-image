# Rebuilding App UI From Reference Image

A reusable Agent Skill for rebuilding mobile/app interfaces from reference screenshots into **real HTML/CSS or React UI**, with emphasis on visual fidelity, maintainable structure, preserved visual assets, and iterative visual QA.

> 中文：这是一个从真实「图片 → HTML → React → 视觉 QA」项目中沉淀出的可复用 Skill。目标不是把截图当背景贴上去，而是把参考图真正重建成可运行、可交互、可继续维护的 UI。

## What problem does this solve?

Rebuilding a UI from a screenshot often fails in predictable ways:

- the first version only resembles the reference loosely;
- developers polish small details before fixing the overall geometry;
- confirmed raster assets are accidentally removed during refactors;
- hero images develop seams, ghost layers, or duplicated backgrounds;
- absolute-position patches accumulate until the page becomes fragile;
- HTML looks acceptable, but the later React refactor drifts away from the reference;
- QA screenshots, temporary overlays, and research files leak into runtime code.

This Skill defines a repeatable workflow to avoid those problems.

## Core principle

**Rebuild the reference as a functioning UI, not as a flattened screenshot.**

The workflow prioritizes:

1. reference dimensions and page geometry;
2. whole-page fidelity before local polish;
3. correct use of raster assets vs. real UI elements;
4. semantic componentization for interactive/repeated regions;
5. same-viewport visual QA;
6. build/runtime verification before completion.

## Workflow

```text
Reference image
      ↓
Lock viewport / dimensions / aspect ratio
      ↓
Decompose the page into semantic regions
      ↓
Decide raster vs HTML/CSS/React
      ↓
Implement the complete page
      ↓
Compare at the same viewport
      ↓
Fix macro geometry first
      ↓
Fix typography / crop / icons / spacing
      ↓
Add interactions and navigation
      ↓
Build / type / lint / test
      ↓
Completion gate
```

### 1. Lock the reference

Before coding, establish:

- reference width and height;
- target viewport;
- aspect ratio;
- major sections;
- important crop boundaries;
- interactive hotspots.

Do not start by guessing component sizes independently.

### 2. Separate raster from real UI

Keep visual content as raster when it is genuinely image-based, but rebuild interface elements as real UI whenever practical.

Typical examples:

- **Raster:** hero photography, pet/product artwork, complex illustrations.
- **HTML/CSS/React:** headers, cards, pills, buttons, text, navigation, status indicators.

Avoid screenshot-as-background shortcuts for the whole interface.

### 3. Build the whole page first

Implement the complete page structure before repeatedly micro-tuning individual components.

The page should first become structurally correct:

- header / identity area;
- status blocks;
- hero / primary visual;
- main cards;
- floating or hidden actions;
- bottom navigation.

Only then move into pixel-level refinement.

### 4. Preserve confirmed assets

Once a visual asset has been confirmed, preserve it through React/CSS refactors unless replacement is explicitly requested.

Do not silently replace, remove, or recreate a correct source asset just because the surrounding layout is being reorganized.

### 5. Run visual QA from macro to micro

Always compare at the **same viewport as the reference**.

Recommended order:

1. frame / overall scale;
2. major section positions;
3. width, height, padding, gaps;
4. image crop and `object-position`;
5. typography;
6. icons and decorative details.

Fix large geometry errors before small cosmetic ones.

A development-only reference overlay can be useful for alignment, but it must never ship to production.

### 6. Reject patch-layer fixes

Do not hide structural mistakes with arbitrary:

- masks;
- floor extensions;
- blend patches;
- duplicate hero layers;
- decorative cover-up elements.

If the reference only needs one raster hero layer, keep one raster hero layer.

### 7. Verify runtime quality

Before declaring the page complete:

- run the available build/type/lint/tests;
- verify route loading;
- test major click targets;
- verify navigation;
- check that no QA overlay ships to production;
- confirm there are no ghost layers, seams, or duplicated assets.

## Visual QA checklist

The detailed checklist lives in:

[`references/visual-qa-checklist.md`](references/visual-qa-checklist.md)

Key rejection conditions include:

- unintended white margins;
- global scaling mismatch;
- hero/background seams;
- collapsed card spacing;
- status bar drift;
- bottom-navigation drift;
- ghost or duplicate layers;
- confirmed assets disappearing after refactor;
- temporary QA overlays included in production.

## Repository structure

```text
rebuilding-app-ui-from-reference-image/
├── README.md
├── SKILL.md
└── references/
    ├── visual-qa-checklist.md
    └── workflow-pattern.md
```

### `SKILL.md`

The core reusable instructions for an AI coding agent.

### `references/workflow-pattern.md`

Stable workflow lessons distilled from real reference-driven UI reconstruction work.

### `references/visual-qa-checklist.md`

A focused checklist for comparing the implementation against the reference image.

## When to use this Skill

Use it when you need to:

- rebuild a mobile UI from one or more screenshots;
- convert a static reference into HTML/CSS;
- move a visually matched HTML prototype into React;
- refactor an existing reference-based page without losing fidelity;
- preserve confirmed raster assets while improving structure;
- perform iterative visual QA on a screenshot-driven implementation.

It is especially useful when the target UI must be both **visually faithful** and **maintainable after the first reconstruction**.

## Example prompt

```text
Use the rebuilding-app-ui-from-reference-image skill to rebuild the attached
mobile UI in React.

Requirements:
- match the reference at its original viewport;
- implement the full page before micro-adjustments;
- preserve all confirmed raster assets;
- use real HTML/React for cards, text, buttons, and navigation;
- fix macro geometry before typography polish;
- do not use the full screenshot as the page background;
- do not add arbitrary mask/floor/blend patch layers;
- run visual QA and project checks before declaring completion.
```

## Design philosophy

This Skill follows a simple hierarchy:

> **Correct structure → correct geometry → correct assets → correct details → working interaction.**

A UI that looks close in one screenshot but is built from fragile patches is not considered complete. A successful reconstruction should remain understandable, editable, and extensible after the initial visual match.

## Origin

This Skill was distilled from an iterative real-world workflow that moved from **reference image → HTML/CSS → React componentization → visual QA → runtime verification**. The repeated failure modes and successful fixes were converted into reusable rules so the same reconstruction process can be applied to future app UI work.

## License

No license has been added yet. Add one before reuse/distribution if you want to define explicit permissions for others.
