# Progress — invoice-exceptions

> SIMULATED TEST. Fictional company and people; eval and shadow numbers are simulated. Dates after 2026-12-14 are a simulated timeline.

Read this file first, every session. Update it after every step.

- **Size:** Full
- **Current phase and step:** Phase 5 Sustain — Step 13 done; rollout stage 1 (PM, every case reviewed) running since 2027-03-08.
- **Next action:** First weekly sampled review (30 live PM cases) on 2027-03-15 — Lena Ortiz; then measure BM2 cycle time at end of stage 1 (closes B2).
- **Waiting on:** Daniel Okafor — Q5 (can DUP ever leave 100 % review?), due 2027-06-30, since 2027-02-22.
- **Last updated:** 2027-03-08

Folder files: `00 Progress` · `01 Brief` · `02 Fit scorecard` · `03 Requirement document` · `04 Architecture` · `05 Platform` · `06 Acceptance criteria` · `07 Golden dataset` · `08 Improvement log` · `09 Production checklist` · `10 Shadow scorecard` · `11 Sign-off pack` · `12 Rollout plan` · `13 Runbook` (numbered by the order of `references/state.md`, not by step; see `01 Brief.md` A2).

Current versions: criteria **v2** · golden dataset **v4** (62 cases, 13 held-out) · agent **v0.9** (model MODEL_VERSION_1).

## Gates

| Gate | Status | Approver | Date | Evidence |
|---|---|---|---|---|
| G1 Route decided | passed — Build | Priya Raman | 2026-12-14 | `02 Fit scorecard.md` (14/15, 14/15, 4/5) |
| G2 Design approved, criteria locked | passed — criteria v1 LOCKED; v2 by change rule 2027-02-03 | Priya Raman (compliance review: Daniel Okafor) | 2027-01-08 | `03`, `04`, `05`, `06 Acceptance criteria.md` v1 |
| G3 Evals pass (held-out) | passed (2027-02-01, RUN-G3a) → needs re-approval (2027-02-03, criteria v2) → **passed** (RUN-G3b) | Priya Raman | 2027-02-04 | `08 Improvement log.md` RUN-G3b, dataset v3, agent v0.8 |
| G4 Shadow pass | passed | Priya Raman | 2027-02-22 | `10 Shadow scorecard.md`; RUN-09, RUN-H4 |
| G5 Go-live sign-off | no-go 2027-02-24 (B3–B5) → **passed — GO** | Daniel Okafor | 2027-03-02 | `11 Sign-off pack.md` |

Status values: not started · in progress · passed · needs re-approval · sent back.

## Steps

| Step | Status | Evidence (file, run, version) | Commit or branch |
|---|---|---|---|
| 01 Prioritize | done 2026-12-14 | `02 Fit scorecard.md`; G1 | not committed (test folder, no git repo) |
| 02 Discover | done 2026-12-22 | `03 Requirement document.md` (R1–R9, Q1–Q3 resolved; Q4 raised at demo 2027-01-15, R10 added 2027-01-19; Q5 open) | not committed |
| 03 Agent architecture | done 2026-12-29 | `04 Architecture.md` (tools updated Rounds 2, 4, 5) | not committed |
| 04 Platform | done 2027-01-05 | `05 Platform.md` | not committed |
| 05 Acceptance criteria | done 2027-01-08 | `06 Acceptance criteria.md` v1 LOCKED; G2 | not committed |
| 06 Prototype | done 2027-01-15 | Agent v0.1 (instructions from AP-PROC-12 rev. 3 + `03`; tools per `04`; wired to ERP sandbox and test mailbox). Demo to Lena Ortiz and Tomás Varga 2027-01-15 → Q4, 3 new cases. Built in Sam Becker's agent repo (simulated; no files in this folder) | not committed (simulated) |
| 07 Evals | done 2027-01-18 | `07 Golden dataset.md` v1 (48 cases, 10 held-out, graders AC1–AC5, E1–E4) | not committed |
| 08 Improvement rounds | done 2027-01-28 | `08 Improvement log.md` Rounds 1–7 (Round 3 failed, reverted in Round 4); dataset v2 (C5 corrected); G3 RUN-G3a | not committed |
| 09 Production setup | done 2027-02-05 | `09 Production checklist.md`; smoke 5/5; criteria v2 change, Round 8, RUN-G3b | not committed |
| 10 Shadow mode | done 2027-02-19 | `10 Shadow scorecard.md` (200 graded of 812); dataset v4; Round 9; RUN-H4; G4 | not committed |
| 11 Go-live sign-off | done 2027-03-02 | `11 Sign-off pack.md`; G5 attempt 1 no-go, attempt 2 GO | not committed |
| 12 Rollout | done 2027-03-03 (rollback section 2027-02-25) — stage 1 running | `12 Rollout plan.md` | not committed |
| 13 Maintain | done 2027-03-05 | `13 Runbook.md` (owners named 2027-02-25) | not committed |

## Blockers and risks

| ID | Blocker or risk | Owner | Raised | Due |
|---|---|---|---|---|
| B1 | No test mailbox for the email connector (readiness: Systems 0) | Sam Becker | 2026-12-14 | 2027-01-08 — **closed** 2027-01-07 |
| B2 | BM2 cycle time cannot be measured in shadow; projected only | Priya Raman | 2027-02-19 | end of rollout stage 1 — **open** |
| B3 | G5: no rollback trigger | Priya Raman | 2027-02-23 | 2027-02-26 — **closed** 2027-02-25 |
| B4 | G5: AP clerks not trained | Lena Ortiz | 2027-02-23 | 2027-03-01 — **closed** 2027-03-01 |
| B5 | G5: written procedure not updated to target process | Priya Raman | 2027-02-23 | 2027-03-01 — **closed** 2027-03-01 (AP-PROC-12 rev. 4) |
| B6 | Risk: experts' 4 h/week each limits shadow grading and weekly samples | Priya Raman | 2027-02-05 | ongoing — mitigated by stratified samples |

## Going back / gate history

- 2027-02-03: criteria v2 (change rule) made G3 depend on a changed value → G3 "needs re-approval"; re-passed 2027-02-04.
- 2027-02-24: G5 no-go; work held in Phase 4; Step 12 rollback section and Step 13 owners pulled forward.

## Not yet written down

Nothing outstanding.

## Reusable parts produced

Fit scorecard (`02`), erp-ap and mailbox connectors, contract-list and cost-centre connectors, sandboxed runtime with cost limits, eval harness with snapshot test connectors, golden dataset v4 and graders, criteria framework (`06` structure incl. HC/AR/BM IDs), redaction script RS-1 (IT security), rollout taper and runbook.
