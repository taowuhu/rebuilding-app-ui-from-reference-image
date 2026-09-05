---
name: rebuilding-app-ui-from-reference-image
description: Use when rebuilding a mobile or app UI from one or more reference screenshots/images into HTML/CSS or React, especially when visual fidelity, existing raster assets, responsive frame behavior, and iterative visual QA matter.
---

# Rebuilding App UI From Reference Image

## Overview
Rebuild the reference as a functioning UI, not as a flattened screenshot. Preserve confirmed visual assets, infer structure from the image, implement the full page first, then refine through visual QA.

## Core Workflow
1. Lock the reference dimensions, aspect ratio, target viewport, major sections, and interactive hotspots.
2. Split the page into semantic regions and decide what remains raster versus what becomes HTML/CSS/React.
3. Implement the complete page before micro-adjusting individual components.
4. Preserve confirmed source assets during refactors; defer asset replacement unless explicitly requested.
5. Compare against the reference at the same viewport. Fix macro geometry before typography or icon polish.
6. Run build/type checks/tests and verify routes, click targets, navigation, and absence of ghost/duplicate layers.
7. Report changed files, component structure, key layout decisions, and remaining mismatches.

## Decision Rules
- Whole-page fidelity before local perfection.
- Large layout errors before small decorative differences.
- Real reusable UI before screenshot-as-background shortcuts.
- Preserve confirmed assets during refactors.
- Do not over-componentize static one-off decoration.
- Do not add arbitrary masks, floor extensions, blend patches, or decorative repair layers unless the reference truly requires them.
- A development-only reference overlay is allowed for alignment; never ship it to production.
- Keep runtime code/assets separate from QA screenshots, notes, and research artifacts.

## Completion Gate
Complete only when:
- the page matches the reference at the target viewport,
- confirmed assets are preserved,
- core interactions work,
- project checks pass,
- no obvious ghosting, duplication, or seams remain,
- and remaining deviations are documented.
