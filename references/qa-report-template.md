# Evidence-backed report template

Use after the *actual* task; do not pre-populate PASS. Store reports in the project's existing QA location if it has one. Never commit personal data in screenshot fixtures.

```markdown
# UI Parity QA — <task ID>

## Scope and baseline
- Mode / feature / requested screens:
- Baseline branch / commit (or unavailable):
- Target platform(s):
- Reference source(s) and approval: APPROVED | PROVISIONAL | MISSING
- Protected behavior, assets and out-of-scope pages:

## Screen-by-screen results
| Screen ID | reference | route | viewport / platform | visual | interaction | assets | screenshot evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |

## Defects and corrective work
| ID | screen | severity | evidence | root cause | action | recapture | status |
| --- | --- | --- | --- | --- | --- | --- | --- |

## Actual commands
| Command / manual action | Environment | PASS / FAIL / BLOCKED | Evidence / reason |
| --- | --- | --- | --- |

## Final gates
- Runtime visual comparison: PASS | FAIL | BLOCKED | NOT_APPLICABLE
- Design signoff: APPROVED | PENDING | NOT_APPLICABLE (include source or revision)
- Navigation / interaction: PASS | FAIL | BLOCKED | NOT_APPLICABLE
- Business regression: PASS | FAIL | BLOCKED | NOT_APPLICABLE
- Build / checks: PASS | FAIL | BLOCKED | NOT_APPLICABLE
- Assets: PASS | FAIL | BLOCKED | NOT_APPLICABLE
- Responsive / platform coverage: PASS | FAIL | BLOCKED | NOT_APPLICABLE

## Handoff
- Changed files / commits:
- Completed scope / partially completed scope:
- Known limitations and outstanding work:
- Rollback instructions, if applicable:
```

Rules: Only a check executed with evidence can be `PASS`. If runtime/device is inaccessible, mark that exact gate `BLOCKED`. Source-level test success is not proof of rendered UI parity. A P0/P1 unresolved defect prevents overall acceptance; a P2/P3 waiver needs an explicit recorded decision.
