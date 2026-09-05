# Visual QA Checklist

## Frame and macro layout
- Same target viewport as reference.
- Correct page frame width/height behavior.
- No unintended white margins or global scaling.
- No hero/background seams.

## Major regions
Check in this order:
1. Header / identity area
2. Status / information pills
3. Hero / primary visual
4. Main cards
5. Floating or hidden actions
6. Bottom navigation

## Geometry
Compare x/y position, width/height, padding, gaps, alignment, radius, crop, object-position, clipping.

## Typography
Compare size, weight, line height, letter spacing, wrapping, baseline alignment.

## Raster assets
- Correct asset remains present.
- Scale and crop match reference.
- `object-fit` / `object-position` are intentional.
- Refactors did not silently replace or remove confirmed assets.

## Reject if these remain
- ghost/duplicate layers
- hero seam
- collapsed card spacing
- status bar or bottom-nav drift
- QA overlay shipped to production
- arbitrary visual patch layers replacing correct structure

## Runtime checks
Run the project's build/type/lint/tests as available, then verify route loading, major click targets, navigation, and runtime stability.
