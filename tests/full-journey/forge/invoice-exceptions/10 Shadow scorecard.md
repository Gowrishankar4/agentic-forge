# Shadow scorecard — invoice-exceptions

> SIMULATED TEST. Shadow results are **simulated**, internally consistent numbers.

The agent runs on live cases; its outputs are not acted on.

- **Period or case count agreed:** 2027-02-08 to 2027-02-19 (two weeks), and at least 200 graded cases (assumption A4 in `01 Brief.md`). Actual: 812 live exceptions processed; stratified sample of 200 graded by Lena Ortiz and Tomás Varga (expert time 8 h/week total cannot grade all).
- **Rubric:** the same graders as the golden dataset (`07 Golden dataset.md`, Graders), criteria version 2.
- **Agent version:** v0.8 throughout shadow (v0.9 built from shadow errors, checked by RUN-09 and RUN-H4 in `08 Improvement log.md`).

## Results

| Case type | Cases | Agent pass rate | Current process pass rate | Agent critical errors |
|---|---|---|---|---|
| PM (AC1 ≥ 92 %) | 110 | 102/110 = 92.7 % | 99/110 = 90.0 % | 0 |
| MPO (AC2 ≥ 90 %) | 60 | 55/60 = 91.7 % | 53/60 = 88.3 % | 0 |
| DUP (AC3 ≥ 95 %) | 20 | 19/20 = 95.0 % | 20/20 = 100 % | 0 (the 1 failure flagged the duplicate but linked the wrong original — not E1) |
| OTH (AC4 ≥ 95 %) | 10 | 10/10 = 100 % | 10/10 = 100 % | 0 |
| **All types (BM3)** | 200 | **186/200 = 93.0 %** | **182/200 = 91.0 %** | **0** |
| Email drafts (AC5 ≥ 90 %) | 138 drafts | 131/138 = 94.9 % | 125/138 = 90.6 % (clerk emails) | 0 (no E4) |

The 7 draft failures were all on cases already counted among the 14 decision errors.

Business metrics (BM IDs in `06 Acceptance criteria.md`):

| Metric | Shadow result | Note |
|---|---|---|
| BM1 touch time | 7 min median with the agent's card vs 18 min baseline (40 timed cases, Lena Ortiz) | Timed by having clerks apply the card in a sandbox copy |
| BM2 cycle time | **Not measurable in shadow** (outputs not acted on). Projected 2.0 working days from touch-time saving and queue model | Confirm in rollout stage 1 (`12 Rollout plan.md`) |
| BM3 overall pass rate | 93.0 % vs 91.0 % | Met |

## Errors added to the golden dataset

14 agent decision errors → C49–C62 (dataset v4). Examples:

| Live case reference | New case ID | Error type |
|---|---|---|
| LIVE-S-031 | C49 | E5 (freight on blanket PO) |
| LIVE-S-118 | C52 | E5 in shadow (multi-line variance; would be E2 if a line were approved) |
| LIVE-S-064 | C57 | E6 (reassigned cost centre) |
| LIVE-S-142 | C62 | E5/AC3 (wrong original linked) |
| (10 more) | C50–C51, C53–C56, C58–C61 | E5 ×6, E6 ×4 |

## G4

- **Criteria met on live cases:** yes — AC1–AC5 all at or above target; 0 critical errors.
- **Business metrics against the current process:** BM3 beats (93.0 % vs 91.0 %); BM1 beats (7 vs 18 min); BM2 projected only (risk logged, `00 Progress.md` B2). DUP below current process (95 % vs 100 %) → DUP stays on 100 % human review (HC4).
- **Approver and date:** Priya Raman, 2027-02-22 — "G4 passed. Keep duplicates on full review." Evidence: this scorecard + RUN-09 and RUN-H4.
