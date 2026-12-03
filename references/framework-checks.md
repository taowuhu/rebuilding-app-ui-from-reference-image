# Framework-aware UI verification

Follow **existing project conventions**, not new framework defaults. These are checklists, not mandates to migrate tooling. Record actual target platform before claiming anything runs.

## HTML / CSS / React

- Preserve active routing model and state ownership; do not replace dynamic widgets with static screenshot fragments.
- Confirm responsive layout without full-page transform scaling. Check actual font loading, images, interactions and focus states.
- For client components, confirm interactions are wired. For SSR/hydrated apps, check that the rendered client state matches the intended visual target.

## Vue 3 / Pinia

- Respect reactive ownership, store actions, persisted state and component lifecycle. Avoid direct mutation of props or parallel second sources of truth.
- Check conditional branches and `v-for` keys, template overflow, event handlers and navigation state.

## UniApp + Vue3 + Pinia

- Identify **which targets are real requirements**: H5, iOS, Android, WeChat mini-program or other supported builds. Do not claim all are checked by testing H5 alone.
- Respect UniApp-supported tags/components, routing configuration and platform APIs; do not transplant browser-only HTML/CSS or Web APIs unquestioningly.
- Check `rpx`/px and safe-area assumptions, status bar, nav/header, scroll containers, keyboard rise, `tabBar` and native/custom navigation selection.
- Inspect actual persistence/hydration and permissions, device states, request failures, platform guards and asset paths. Preserve login/logout and session handling if they already exist.
- If full native runtime is unavailable, still run feasible static checks/H5 build, then explicitly report iOS/Android/mini-program as `BLOCKED` or `NOT_APPLICABLE` rather than `PASS`.

## Cross-cutting checks

- Layout: smallest supported device, large supported device, long localized text, text scaling and orientation if in scope.
- Interaction: touch target discoverability, keyboard navigation where applicable, focus visibility, labels and contrast; do not claim formal accessibility compliance without tests.
- Safety: do not expose sensitive user data in screenshot fixtures or committed QA artifacts.
