# Rollout plan — invoice-exceptions

> SIMULATED TEST. Rollback section written early (2027-02-25) because G5 needs it; rest completed 2027-03-03.

- **Style:** by case type (Recommended; chosen by Priya Raman, 2027-03-03)
- **Order of case types (best in shadow first):** 1 PM (beat current process by 2.7 points, largest volume) → 2 MPO (beat by 3.4 points) → 3 OTH (escalation summaries only) → 4 DUP last, recommendations only, always confirmed by a person (HC4; below current process in shadow). Shadow results: `10 Shadow scorecard.md`.

## Human review taper

| Stage | Review level | Rule to move to the next stage |
|---|---|---|
| 1 | Every case (PM from 2027-03-08; MPO added after 2 weeks with no critical error) | 500 live cases of the type with 0 critical errors and sampled pass rate ≥ target (AC1/AC2) → Priya Raman decides |
| 2 | 1 case in 5 reviewed before action; others applied by clerk with one-click confirm | further 1,000 cases, 0 critical errors, weekly sample ≥ target for 4 weeks |
| 3 | 1 case in 10 | stays; any critical error returns the type to stage 1 |
| DUP | Every case, permanently (HC4) | Only by a criteria change (open question Q5, owner Daniel Okafor) |

## Cutover

Exceptions open on 2027-03-08 stay with the clerk who holds them; the agent prepares cards only for exceptions created or re-opened from 2027-03-08 06:00. Shadow queue switched off the same day.

## Rollback

- **Trigger:** any critical error (E1–E4) found in a live case, **or** sampled pass rate below target for any live case type two weeks in a row, **or** cost per case above EUR 0.50 for three days.
- **Who pulls it:** Priya Raman (deputy: Lena Ortiz); Daniel Okafor informed same day.
- **How:** kill switch stops new runs; cards stop appearing; clerks work the old way (AP-PROC-12 rev. 4 §1 "manual fallback"). Re-enable only after the fix passes the full set and held-out (`13 Runbook.md`).

## Training and change

Clerks stop researching and start reviewing: they read the card, check the evidence links, accept, edit or reject with a reason code. Why: research took most of the 18 minutes. Training: two 1-hour sessions (Lena Ortiz), 2027-02-26 and 2027-03-01, 14 clerks. Questions: AP team channel, Lena Ortiz first, Sam Becker for tool faults.
