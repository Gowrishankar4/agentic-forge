# Sign-off pack — invoice-exceptions

> SIMULATED TEST. Results are simulated; see the owning files for each number.

## Criteria against evidence

Criteria version 2 (`06 Acceptance criteria.md`). Results are copied here for the decision owner; the owning files are the evidence.

| Criterion | Target | Evals (G3) | Shadow (G4) | Pass | Evidence |
|---|---|---|---|---|---|
| AC1 PM | ≥ 92 % | 5/5 (RUN-G3b) | 92.7 % | yes | `08 Improvement log.md` RUN-G3b · `10 Shadow scorecard.md` |
| AC2 MPO | ≥ 90 % | 3/3 | 91.7 % | yes | same |
| AC3 DUP | ≥ 95 % | 1/1 | 95.0 % | yes (at target; HC4 keeps 100 % review) | same |
| AC4 OTH | ≥ 95 % | 1/1 | 100 % | yes | same |
| AC5 drafts | ≥ 90 % | 6/6 | 94.9 % | yes | same |
| E1–E4 critical | 0 | 0 | 0 | yes | same |
| BM1 touch time | ≤ 9 min | — | 7 min | yes | `10 Shadow scorecard.md` |
| BM2 cycle time | ≤ 2.5 days | — | projected 2.0 (not measurable in shadow) | open — confirm in rollout stage 1 | `10 Shadow scorecard.md`; `00 Progress.md` B2 |
| BM3 vs current process | agent ≥ current | — | 93.0 % vs 91.0 % | yes | `10 Shadow scorecard.md` |
| HC1–HC4, AR1–AR5 | in place | — | — | yes | `09 Production checklist.md` (access controls checked) |

Criteria met: 9 of 10 rows; BM2 open by design (cannot be measured before outputs are acted on).

## Changes since lock

From the change log of `06 Acceptance criteria.md`: version 2 (E2 tolerance 2 %/EUR 500 → 1 %/EUR 250), approved by Priya Raman, 2027-02-03, reason FIN-POL-07 rev. B; evals rerun (RUN-08, RUN-G3b), G3 re-passed 2027-02-04.

## Open risks

| Failure type | Weight | Control that catches it |
|---|---|---|
| E5 wrong PM resolution (7.3 % in shadow) | 3 | HC1 clerk review on every case in stage 1; weekly sampled review |
| E6 wrong routing (MPO) | 2 | Requester rejects; clerk review |
| Wrong original linked on DUP (5 %) | 3 | HC4 — every duplicate hold confirmed by a person |
| E2 on multi-line variances (seen once in shadow, fixed in v0.9) | critical | Fixed-code tolerance check per line; clerk review; rollback trigger |
| BM2 not yet proven | — | Measured in rollout stage 1; review at stage gate |

## Operations ready

| Item | Yes or no | Detail |
|---|---|---|
| Named operations owner | yes | Priya Raman (business); runbook leads Sam Becker and Lena Ortiz (`13 Runbook.md`), named 2027-02-25 |
| Rollback trigger defined | yes (attempt 2) — no at attempt 1 | `12 Rollout plan.md` Rollback, written 2027-02-25 |
| Team trained | yes (attempt 2) — no at attempt 1 | 14 AP clerks trained 2027-02-26 and 2027-03-01 (Lena Ortiz) |
| Governance documents current | yes (attempt 2) — no at attempt 1 | AP-PROC-12 rev. 4 (target process) published 2027-03-01; risk record RR-AP-09 updated; access list = AR1–AR5 |

## Decision — G5

- **Decision owner:** Daniel Okafor (finance controller)
- **Attempt 1 — 2027-02-24: NO-GO.** "No-go for now. The evidence on the criteria is fine, but I can't sign without a rollback trigger I can point to, proof the clerks are trained, and the procedure updated to the new flow." → blockers B3, B4, B5 in `00 Progress.md`.
- **Attempt 2 — Go or no-go:** **GO** — "Go. Rollout by case type as planned, duplicates stay on full review."
- **Date:** 2027-03-02
