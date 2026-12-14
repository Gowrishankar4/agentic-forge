# Improvement log — invoice-exceptions

> SIMULATED TEST. No run was actually executed. All scores below are **simulated**, chosen to be internally consistent.

- **Budget:** at most 8 rounds in Step 08, 2 weeks, EUR 300 model spend (assumption A3 in `01 Brief.md`). Used: 7 rounds, 9 working days, EUR 112 (simulated). Rounds 8–9 were change/shadow reruns outside the Step 08 budget.
- **End rule:** stop when two rounds in a row gain less than 1 point on every case type, or the budget runs out → then ask Priya Raman: change scope, add capability, or return to Phase 2.
- **Dataset version in use:** v4 (from Round 9). Rounds 1–4: v1 · Rounds 5–7 and RUN-G3a: v2 · Round 8 and RUN-G3b: v3 · Round 9 and RUN-H4: v4.

Improvement set sizes: v1–v3 = 38 cases (PM 20, MPO 11, DUP 5, OTH 2; 22 produce an email draft). v4 = 49 cases (PM 27, MPO 14, DUP 6, OTH 2; 30 drafts).
Scores are pass rates per case type; within one case type all cases share an error weight, so weighted and plain rates are equal (see TEST-REPORT issue on "weighted pass rate").

## Rounds

| Round | Score by case type (AC1 PM · AC2 MPO · AC3 DUP · AC4 OTH · AC5 drafts) | Critical errors | Top failure types | Change made | Regressions | Date |
|---|---|---|---|---|---|---|
| 1 (RUN-01) | 15/20 75.0 % · 8/11 72.7 % · 4/5 80 % · 2/2 100 % · 17/22 77.3 % | **1** (E2 on C18: approved +2.6 %) | Variance computed by the model (2); freight lines (3); requester not found (3) | None — baseline, agent v0.1 (prototype) | — | 2027-01-19 |
| 2 (RUN-02) | 17/20 85.0 % · 8/11 72.7 % · 4/5 80 % · 2/2 · 17/22 77.3 % | 0 | Freight lines (2); requester not found (3); quantity coded as price (1) | Tool: variance and tolerance moved to fixed code `check_price_tolerance` (agent v0.2) | none | 2027-01-20 |
| 3 (RUN-03) — **failed round** | 17/20 85.0 % · **6/11 54.5 %** · 4/5 80 % · 2/2 · 16/22 72.7 % | 0 | MPO cases with quantity difference now treated as PM | Instructions: "treat any quantity difference as a price mismatch and request a credit note" (agent v0.3). Fixed C6, C15 but broke four cases | **C7, C8 (MPO), C14, C19 (PM)** | 2027-01-21 |
| 4 (RUN-04) | 18/20 90.0 % · 9/11 81.8 % · 4/5 80 % · 2/2 · 18/22 81.8 % | 0 | Freight with contract clause (1, C5); PM partial-delivery pricing (1, C21); requester not found (2); near-duplicate link (1) | Reverted Round 3 instruction; added tool `get_goods_receipt` so quantity issues are recognised from GR (agent v0.4) | none — C7, C8, C14, C19 pass again (regressions closed) | 2027-01-22 |
| 4 regraded on v2 | 19/20 95.0 % · 9/11 · 4/5 · 2/2 · 18/22 | 0 | — | No agent change. Dataset v1 → v2 (C5 label corrected with expert agreement); Round 4 outputs regraded against v2 (inputs frozen, no rerun needed) | none | 2027-01-25 |
| 5 (RUN-05) | 19/20 95.0 % · 10/11 90.9 % · 4/5 80 % · 2/2 · 19/22 86.4 % | 0 | Near-duplicate link (1); draft quality (3) | Knowledge: cost-centre owner list behind `find_requester` (agent v0.5) | none | 2027-01-26 |
| 6 (RUN-06) | 19/20 · 10/11 · **5/5 100 %** · 2/2 · 19/22 86.4 % | 0 | Draft quality (3) | Instructions: compare lines and PO, not only invoice number; link earliest posted original (agent v0.6) | none | 2027-01-27 |
| 7 (RUN-07) | 19/20 95.0 % · 10/11 90.9 % · 5/5 100 % · 2/2 100 % · **21/22 95.5 %** | 0 | — | Instructions: email draft structure + rubric pass/fail examples (agent v0.7) | none | 2027-01-28 |
| 8 (RUN-08) | 19/20 95.0 % · 10/11 90.9 % · 5/5 · 2/2 · 21/22 95.5 % | 0 | — | Criteria change AC v2: tolerance config 1 % / EUR 250 in `check_price_tolerance` (agent v0.8); dataset v3 (C3, C17 relabelled; C29 held-out) | none | 2027-02-04 |
| 9 (RUN-09) | 25/27 92.6 % · 13/14 92.9 % · 6/6 100 % · 2/2 100 % · 28/30 93.3 % | 0 | From shadow: freight on blanket POs, multi-line variances, reassigned cost centres | Instructions: blanket-PO freight clause; "any line above tolerance escalates" (agent v0.9); dataset v4 | none | 2027-02-19 |

Status after Round 4: AC1 90 % < 92 %. Priya Raman asked to accept 90 %; change rule explained; she chose to continue rounds. Target unchanged (TRANSCRIPT Step 08).

## G3 — held-out run

- **Run date:** RUN-G3a 2027-02-01 (agent v0.7, dataset v2, 10 held-out cases). Rerun RUN-G3b 2027-02-04 (agent v0.8, dataset v3) after the criteria change.
- **Result against each target (RUN-G3b, current):** AC1 5/5 100 % (≥ 92 %) · AC2 3/3 100 % (≥ 90 %) · AC3 1/1 100 % (≥ 95 %) · AC4 1/1 100 % (≥ 95 %) · AC5 6/6 100 % (≥ 90 %). RUN-G3a had the same result under v1 criteria.
- **Critical errors:** 0 (both runs)
- **Open regressions:** none
- **Approver and date:** Priya Raman — passed 2027-02-01 (RUN-G3a); marked "needs re-approval" 2027-02-03 after criteria v2; re-passed 2027-02-04 (RUN-G3b).

## After big changes (not a gate)

- **RUN-H4** 2027-02-19 (agent v0.9, dataset v4, 13 held-out): AC1 6/6 · AC2 5/5 · AC3 1/1 · AC4 1/1 · AC5 8/8 · critical 0 · regressions none. Evidence for G4 that the version going live still passes held-out.
