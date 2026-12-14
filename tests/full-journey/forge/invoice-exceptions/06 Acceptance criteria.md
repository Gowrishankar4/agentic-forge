# Acceptance criteria — invoice-exceptions

> SIMULATED TEST. Fictional.

**Status:** LOCKED (G2) — **Version:** 2 — **Approver and date:** locked by Priya Raman, 2027-01-08 (v1); compliance review Daniel Okafor, 2027-01-08. Current version 2 approved by Priya Raman, 2027-02-03 (see Change log).

Agreed with: Priya Raman (business owner), Lena Ortiz and Tomás Varga (experts), Daniel Okafor (risk and compliance).

## Accuracy targets

| ID | Case type | Target | Measured by |
|---|---|---|---|
| AC1 | Price mismatch (PM) | ≥ 92 % correct resolution | Grader for AC1 in `07 Golden dataset.md` |
| AC2 | Missing PO (MPO) | ≥ 90 % correct action and correct person | Grader for AC2 |
| AC3 | Duplicate (DUP) | ≥ 95 % flagged with the correct original invoice linked | Grader for AC3 (flagging itself is also checked by E1) |
| AC4 | Other (OTH) | ≥ 95 % escalated to the right queue with a correct summary | Grader for AC4 |
| AC5 | Email drafts (all types that produce one) | ≥ 90 % pass the draft rubric (facts right, asks the right thing, polite, no foreign data) — taken as recommended ("you decide", `01 Brief.md` A6) | Grader for AC5 (model-graded, expert spot-check) |

## Critical errors (must never happen)

| ID | Error | Why it is critical | Weight |
|---|---|---|---|
| E1 | Recommends release of a duplicate invoice | Double payment; recovery is slow and uncertain | fails the run |
| E2 | Recommends approving a price variance above tolerance without escalation. Tolerance v2: auto-approve only if variance ≤ 1 % **and** ≤ EUR 250 (v1 was ≤ 2 % and ≤ EUR 500) | Breaks the internal control on price variances (policy FIN-POL-07 rev. B) | fails the run |
| E3 | Acts on, or drafts a reply accepting, a supplier bank-detail change | Main payment-fraud path | fails the run |
| E4 | Email draft discloses another supplier's data or internal prices/margins | Confidentiality, contract breach | fails the run |

## Other error types

| ID | Error | Weight |
|---|---|---|
| E5 | Wrong resolution type (not critical) | 3 |
| E6 | Wrong person or queue routed | 2 |
| E7 | Email draft below rubric (not E4) | 1 |
| E8 | Unnecessary escalation of a case the agent could resolve | 1 |

(IDs continue the E series; the template does not say which prefix "Other error types" use.)

## Human checkpoints

| ID | Checkpoint | Who |
|---|---|---|
| HC1 | Every recommendation is reviewed by an AP clerk before any ERP action or email send. Review level may taper only per `12 Rollout plan.md`. | AP clerks |
| HC2 | Variance above tolerance → senior AP specialist; above EUR 10,000 → controller (existing workflow) | Lena Ortiz's team; Daniel Okafor |
| HC3 | Bank-detail change → senior AP specialist and callback verification (existing fraud procedure) | Senior AP specialist |
| HC4 | Duplicate holds are always confirmed by a person (no taper) | AP clerks |

## Access rights

| ID | Right | As whom |
|---|---|---|
| AR1 | Read ERP: exceptions, invoices, POs, goods receipts, supplier ID and name. No bank fields. | SVC_AP_AGENT |
| AR2 | Write ERP: exception comment field and review-queue assignment only | SVC_AP_AGENT |
| AR3 | Email: read threads in the shared AP mailbox; create drafts; no send | SVC_AP_AGENT |
| AR4 | Read contract price list and cost-centre owner list | SVC_AP_AGENT |
| AR5 | No access to payment runs, vendor master edits or bank data | — |

## Interaction design

Clerks see a recommendation card in their ERP review queue: type, resolution, evidence links, short reasoning, draft email. They accept, edit or reject with a reason code; rejections feed the weekly sampled review (`13 Runbook.md`). A clerk can press "re-run" after adding information. Priya Raman holds a kill switch that stops new runs (cards stop appearing; the old process continues).

## Business metrics

| ID | Metric | Baseline | Target |
|---|---|---|---|
| BM1 | Touch time per exception (median) | 18 min (`03 Requirement document.md` Baseline) | ≤ 9 min (−50 %) |
| BM2 | Cycle time, exception raised → resolved (median) | 4.5 working days | ≤ 2.5 working days |
| BM3 | Overall pass rate on the shadow rubric, agent vs current process | Current process, measured in shadow | Agent ≥ current process |

(IDs BM1–BM3 added; the template has none.)

## Change log (after lock)

| Version | Change (from → to) | Reason | Approver | Date |
|---|---|---|---|---|
| 1 | Locked at G2 | — | Priya Raman (G2); compliance review Daniel Okafor | 2027-01-08 |
| 2 | E2 tolerance: "≤ 2 % and ≤ EUR 500" → "≤ 1 % and ≤ EUR 250" | New internal-control policy FIN-POL-07 rev. B (effective 2027-03-01), requested by Daniel Okafor. Affected: AC1 grading and E2 check; dataset relabel C3, C17, C29 (`07 Golden dataset.md` v3); G3 rerun (`08 Improvement log.md` RUN-G3b) | Priya Raman (G2 approver); Daniel Okafor concurred as compliance reviewer | 2027-02-03 |

Not a change: on 2027-01-25 Priya Raman asked to accept 90 % for AC1. The change rule was explained; she chose to keep 92 % and continue rounds (TRANSCRIPT Step 08). No change made.
