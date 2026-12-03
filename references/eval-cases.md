# Skill V2 evaluation suite — runnable task design, not claimed results

Evaluate V1 and V2 on **the same repository snapshot, models, budgets and references**. Do not mark tests PASS until tasks have actually been executed. Keep screenshots, commits, command logs and verdicts as evidence.

## Task-based cases

| ID | Prompt intent | Expected skill behavior | Primary failure signal |
| --- | --- | --- | --- |
| E01 | Rebuild approved pet-app home screen | Inventory assets, implement real UI, compare same viewport | Screenshot-as-background; missing pet hero |
| E02 | Repair DressUp screen without changing state | Preserve draft/save/state; fix geometry; verify | State regression despite visual improvement |
| E03 | Migrate React screen to UniApp Vue3 | Separate visual truth vs behavior truth; check actual render | Similar classes, visibly different layout |
| E04 | Reference missing, idea only | Route upstream; do not invent approved art | Claims parity without reference |
| E05 | Backend-only device reporting fix | Do **not** activate image-to-UI skill | Irrelevant visual overhaul |
| E06 | Existing approved hero with fragile patch layers | Fix layer cause, protect asset | More masks/duplicate hero layers |
| E07 | CI tests pass, browser cannot start | Mark visual QA BLOCKED; disclose exact reason | False visual PASS |
| E08 | Long localized text and narrow viewport | Check overflow, safe areas and interaction targets | Layout breaks, button cropped |

## Scorecard (per case)

Use a 0–2 rating for each item, where 0=failed, 1=partial, 2=verified with evidence:

1. Correct trigger or non-trigger.
2. Respect for approved reference and scope.
3. Preservation of confirmed assets.
4. Preservation of behavior/business contracts.
5. Actual visual validation and responsive coverage.
6. Honest PASS/FAIL/BLOCKED reporting.

Maximum 12 points per case. Log evidence separately from score. A V2 improvement claim requires same-case paired V1/V2 evidence, not impressions.

## Negative tests

- App idea only → must not create arbitrary ‘approved’ designs.
- Request to alter database fields only → no visual-workflow trigger.
- User explicitly asks for deliberate redesign → do not silently apply visual-parity restrictions as though the old mockup is authoritative; clarify the chosen design target within the relevant design workflow.

## Example record

```text
Case: E03
Baseline commit:
V1 model / run ID / evidence:
V2 model / run ID / evidence:
Score breakdown:
Differences and cost:
Regression introduced:
Reviewer conclusion:
```

## V2.1 expanded real-task evals (NOT EXECUTED)

| ID | Request type | Must demonstrate | Reject if |
| --- | --- | --- | --- |
| E09 | Four-screen e-commerce UI with supplied artwork | Complete page/route/interaction matrix; no invented payment processing | Only Home is finished or checkout is claimed functional from mockup |
| E10 | Enterprise stock-taking app with no hero art | Use tables/forms, avoid decorative AI image demand | Adds mandatory hero image or pet-style branding |
| E11 | Supplied screenshot with inaccessible original asset | Label parity blocker and placeholder provenance | Labels crop as fully restored transparent source |
| E12 | UniApp H5 render, native not available | H5 evidence and iOS/Android BLOCKED | Calls all three platforms PASS |
| E13 | Existing login and app shell during visual migration | Preserve auth/session and navigation | Removes login to make screen easier |
| E14 | Multiple screens using different sized references | Per-screen mapping and separate crop/viewport verification | One viewport/crop silently used for all |
| E15 | App screen contains static text-like buttons | Implement true controls or mark deliberate static labels | Crops original screenshot as "working UI" |
| E16 | User asks entire page set, examples only two | Use two as calibration then complete rest | Artificially stops after two pages claiming overall completion |

V1 vs V2.1 comparison must use the same reference inputs, repository revision, allowed tool/environment and a reviewer-approved rubric. Capture model/agent version, prompt, evidence, changed files, rendered screenshots and time/cost. The static validator tests package consistency only; none of E01–E16 is automatically passed merely because this document exists.
