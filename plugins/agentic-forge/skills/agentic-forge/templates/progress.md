# 00 Progress — agent name

Read this file first, every session. Update it after every step. This file owns the gate decisions and blockers; for everything else it points to the owning file by ID.

- **Size:** Lite · Full
- **Current step:**
- **Next action:**
- **Waiting on:** (person, what, since when)
- **Agent version in use:** (see 06 Agent build)
- **Open questions:** (Q IDs, owner, due — details in 02 Requirement document)
- **Last updated:**

## Gates

| Gate | Status | Route (G1 only) | Approver | Date | Evidence (file, test number, version) |
|---|---|---|---|---|---|
| G1 Route confirmed | not started | | | | 01 Fit scorecard |
| G2 Design approved, criteria locked | not started | | | | 05 Acceptance criteria |
| G3 Held-out set passes | not started | | | | 08 Improvement log |
| G4 Shadow pass | not started | | | | 10 Shadow scorecard |
| G5 Go-live sign-off | not started | | | | 11 Sign-off pack |

Status values: not started · advisory (saved quick check) · in progress · passed · not passed (date, reason) · needs re-approval · sent back (to step). Earlier attempts stay in the table as their own rows.

## Steps

| Step | Status | Evidence (file, test number, version) | Commit or branch |
|---|---|---|---|
| 01 Prioritize | | | |
| 02 Discover | | | |
| 03 Agent architecture | | | |
| 04 Platform | | | |
| 05 Acceptance criteria | | | |
| 06 Prototype | | | |
| 07 Tests | | | |
| 08 Improvement rounds | | | |
| 09 Production setup | | | |
| 10 Shadow mode | | | |
| 11 Go-live sign-off (with 12 and 13 drafted) | | | |
| 12 Rollout | | | |
| 13 Maintain | | | |

## Blockers and risks

| ID | Blocker or risk | Owner | Raised | Due | Status |
|---|---|---|---|---|---|
| B1 | | | | | |

## Reusable parts produced

(Connectors, runtime, test set, criteria framework, runbooks — listed at the end for the next agent.)
