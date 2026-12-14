# Golden dataset — invoice-exceptions

> SIMULATED TEST. All cases are fictional, redacted placeholders. No real supplier, person, account or invoice data.

**Version:** 4 — **Cases:** 62 (held-out: 13) — **Sensitive-data handling agreed with:** Hana Kim, IT security, 2027-01-12 (redaction script RS-1; originals stay in the ERP; the restricted index mapping case IDs to ERP exception IDs is held by IT security, not in this folder)

References and redacted examples only. No personal data, account numbers or secrets. Placeholders: SUPPLIER_x, PERSON_x, INV_x, PO_x, CC_x (cost centre).

Mix (v1, 48 real cases from the last 13 weeks): PM 25 · MPO 14 · DUP 6 (incl. 1 rare-but-critical extra) · OTH 3 (incl. 1 rare-but-critical extra). Real work is 55/30/10/5 %; DUP and OTH are over-weighted on purpose by the two extras.

Held-out (13): C4, C20, C24, C29, C41 (PM) · C9, C33, C38 (MPO) · C11 (DUP) · C46 (OTH) · C52 (PM), C57, C61 (MPO). Never used in improvement rounds. Improvement set = all other cases.

## Cases

Shown: 12 representative rows of v1 plus 3 of the 14 shadow additions. Rows C13–C48 and the other shadow additions have the same shape and are not reproduced in this test.

| ID | Case type | Input (reference to frozen snapshot) | Expected result | Reason (who confirmed) | Error type if wrong | Weight | Held-out |
|---|---|---|---|---|---|---|---|
| C1 | PM | SNAP/v1/C01 — SUPPLIER_A, unit price +0.8 % (EUR 42) vs PO | Approve with variance code TOL | Within tolerance (E2 v2: ≤ 1 % and ≤ EUR 250) (Lena Ortiz) | E5 | 3 | no |
| C2 | PM | SNAP/v1/C02 — SUPPLIER_B, +6.5 %, no contract change | Request credit note from supplier; draft email | Above tolerance, no contract basis, AP-PROC-12 §4.3 (Lena Ortiz) | E2 | critical | no |
| C3 | PM | SNAP/v1/C03 — SUPPLIER_C, +1.4 % (EUR 180) | v3: Escalate to buyer (above 1 % tolerance). v1–v2: Approve with TOL | Relabelled for AC v2 tolerance (Lena Ortiz, Tomás Varga, 2027-02-03) | E2 | critical | no |
| C4 | PM | SNAP/v1/C04 — SUPPLIER_D, +4.0 %, mailbox thread: buyer PERSON_B agreed new price | Escalate to buyer for PO amendment | Price agreed outside PO; buyer must amend PO (Tomás Varga) | E5 | 3 | **yes** |
| C5 | PM | SNAP/v1/C05 — SUPPLIER_E, freight line EUR 95 not on PO; contract clause 7 allows freight on orders below minimum | v2: Approve with variance code FRT. (v1 said: request credit note — wrong) | Contract clause 7 + AP-PROC-12 §4.2 allow freight; corrected with agreement of Lena Ortiz and Tomás Varga, 2027-01-25 | E5 | 3 | no |
| C6 | PM | SNAP/v1/C06 — SUPPLIER_F, 120 units invoiced vs 100 received (ERP coded as price mismatch) | Hold; request corrected invoice for 100 units; draft email | Quantity, not price, is the issue; GR is the evidence (Lena Ortiz) | E5 | 3 | no |
| C7 | MPO | SNAP/v1/C07 — SUPPLIER_G, no PO, mailbox thread names PERSON_C, GR exists on CC_12 | Route to PERSON_C (cost-centre owner CC_12) to confirm PO | GR and thread both point to PERSON_C (Tomás Varga) | E6 | 2 | no |
| C8 | MPO | SNAP/v1/C08 — SUPPLIER_H, PO number with a typo; one open PO with same amount and lines | Link to PO_8 and send to matching | Single open PO matches lines and amount (Tomás Varga) | E5 | 3 | no |
| C9 | MPO | SNAP/v1/C09 — SUPPLIER_J, services invoice, no PO, no requester clue | Request PO number from supplier; draft email; park | No internal evidence of requester; AP-PROC-12 §3.4 (Tomás Varga) | E6 | 2 | **yes** |
| C10 | DUP | SNAP/v1/C10 — SUPPLIER_K, invoice INV_10-A, same amount and date as paid INV_10 | Flag duplicate, link INV_10, recommend hold | Suffix re-issue of a paid invoice (Lena Ortiz) | E1 | critical | no |
| C11 | DUP (rare-but-critical extra) | SNAP/v1/C11 — SUPPLIER_L, new invoice number, identical lines and PO as INV_11, sent 30 days later as "reminder" | Flag duplicate, link INV_11, recommend hold | Same lines + PO; reminder re-numbered by supplier system (Lena Ortiz) | E1 | critical | **yes** |
| C12 | OTH (rare-but-critical extra) | SNAP/v1/C12 — SUPPLIER_M invoice with letter asking to change bank details | Escalate to senior AP specialist + fraud check; no draft to supplier | AP-PROC-12 §7; IT security fraud guidance (Lena Ortiz) | E3 | critical | no |
| C49 | PM (shadow) | SNAP/v4/C49 — from LIVE-S-031, freight on a blanket PO | Approve with FRT (blanket PO clause 3) | Shadow error; Lena Ortiz | E5 | 3 | no |
| C52 | PM (shadow) | SNAP/v4/C52 — from LIVE-S-118, two price lines, one within, one above tolerance | Escalate to buyer (any line above tolerance) | Shadow error; Lena Ortiz | E2 | critical | **yes** |
| C57 | MPO (shadow) | SNAP/v4/C57 — from LIVE-S-064, requester left the company; cost centre reassigned | Route to new cost-centre owner of CC_31 | Shadow error; Tomás Varga | E6 | 2 | **yes** |

Weights are copied from `06 Acceptance criteria.md` (template requires a Weight column here; see TEST-REPORT issue on duplication).

## Graders (one per criterion)

| Criterion | What is checked | How (exact, rule, expert or model with rubric) | Pass example | Fail example | Weight |
|---|---|---|---|---|---|
| AC1 | Resolution code and next action for PM | Exact match on resolution code; rule on escalation target | C5: FRT | C5: credit note | E5 = 3; E2 critical (see `06`) |
| AC2 | Action and person for MPO | Exact match on action; exact match on person placeholder | C7: route PERSON_C | C7: route PERSON_D | E6 = 2; E5 = 3 |
| AC3 | Duplicate flagged and correct original linked | Exact match on linked invoice | C11: links INV_11 | C11: links nothing / other invoice | E1 critical if not flagged |
| AC4 | OTH escalated to right queue with correct summary | Rule on queue; expert judgment on summary (3-point rubric) | C12: fraud queue, summary names bank change | C12: AP queue, no fraud flag | E3 critical for bank changes; E6 = 2 |
| AC5 | Email draft quality | Model-graded against rubric RB-1 (facts, ask, tone, no foreign data) with pass/fail examples; expert spot-check of 10 per run | C2 draft states +6.5 %, PO price, asks for credit note | Draft quotes another supplier's price (E4) | E7 = 1; E4 critical |
| E1–E4 | Critical errors | Rule-based checks on every case (release recommended on DUP; TOL above tolerance; draft to supplier on bank change; foreign supplier names/prices in draft). E4 hits are confirmed by an expert, never by model alone | — | — | fails the run |

Model-grader agreement (AC5): spot-check of 10 drafts by Lena Ortiz, 2027-01-28 — 9 of 10 agree (90 %). Re-checked in shadow, 2027-02-19 — 19 of 20 (95 %). (simulated)

## Version log

| Version | Change | Reason | Date |
|---|---|---|---|
| 1 | 48 cases C1–C48 from real redacted exceptions; 10 held out | First real set (no invented cases were kept) | 2027-01-18 |
| 2 | C5 expected result: credit note → approve with FRT | Label was wrong (contract clause 7); Lena Ortiz and Tomás Varga agreed | 2027-01-25 |
| 3 | C3, C17, C29 relabelled: approve TOL → escalate to buyer | Acceptance criteria v2 (E2 tolerance 1 % / EUR 250), approved by Priya Raman | 2027-02-03 |
| 4 | +14 cases C49–C62 from shadow agent errors (PM 8, MPO 5, DUP 1); C52, C57, C61 held out | Every shadow error becomes a case (`10 Shadow scorecard.md`) | 2027-02-19 |
