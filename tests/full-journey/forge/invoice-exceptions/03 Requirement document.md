# Requirement document — invoice-exceptions

> SIMULATED TEST. Fictional company, people and numbers. Started 2026-12-15 (day one of Step 02).
> Agentic Prompt skill: not used in this test run; built-in interview used.

## Business problem

AP clerks spend most of their exception time researching, not deciding: opening the invoice, PO, goods receipt, contract price list and mailbox, then working out who to ask. Exceptions wait a median of 4.5 working days, suppliers chase, and early-payment discounts are lost.

## Current state

(Step by step — the detailed current process is owned by `04 Architecture.md`, "Current process". Summary only here.)

Inputs: ERP exception queue (three-way match failures), invoice PDFs, shared AP mailbox, contract price list (shared drive spreadsheet), cost-centre owner list. Decisions: real exception type, resolution, who to ask. Hand-offs: buyer (price), requester (missing PO), senior AP specialist (above tolerance, bank changes), controller (above EUR 10,000). Exceptions: non-EUR invoices, credit notes without reference, bank-detail change requests.

## Baseline

| Metric | Today | Source |
|---|---|---|
| Volume (cases per week) | ~400 (PM 55 %, MPO 30 %, DUP 10 %, other 5 %) | ERP exception report, last 13 weeks (Priya Raman) |
| Cycle time | 4.5 working days median, exception raised → resolved | ERP exception report, last 13 weeks — resolved Q1 on 2026-12-17 |
| Touch time | 18 min median per exception | Time study by Lena Ortiz, 40 cases, Dec 2026 — resolved Q1 |
| Error rate | 3.1 % of resolutions reopened or reversed | ERP reopen log, last 13 weeks — resolved Q1 |
| Quality | Pass rate on the shadow rubric, current process: measured in shadow (see `10 Shadow scorecard.md`) | Not measurable before the rubric exists (noted, see TEST-REPORT issue) |

## Scope

- **In scope:** EUR invoices from the ERP exception queue of types price mismatch (PM), missing PO (MPO), duplicate (DUP), other (OTH, escalate with summary only); recommendation + draft emails.
- **Out of scope:** posting or releasing invoices; payment runs; vendor master data changes; non-EUR invoices (escalate, R10); invoices not raised as exceptions.

## Requirements

| ID | Requirement | Source (expert, document) |
|---|---|---|
| R1 | Read each new exception with its case pack: invoice, PO lines, goods receipt, supplier ID | AP-PROC-12 §2; Lena Ortiz |
| R2 | Decide the real exception type (PM, MPO, DUP, OTH) regardless of the ERP code | Lena Ortiz (ERP code wrong in ~1 in 8 cases) |
| R3 | PM: compute variance in fixed code against PO and contract price list; recommend a resolution per AP-PROC-12 §4 (tolerance per `06 Acceptance criteria.md` E2) | AP-PROC-12 §4 |
| R4 | MPO: identify the requester from goods receipt, cost-centre owner list and mailbox threads; route, or request a PO number from the supplier | Tomás Varga |
| R5 | DUP: compare against invoices of the last 18 months by supplier, amount, lines and PO; recommend hold and link the original | AP-PROC-12 §5 |
| R6 | OTH: escalate with a short summary; bank-detail change requests always go to the senior AP specialist and the fraud check | AP-PROC-12 §7; IT security |
| R7 | Draft (never send) emails to supplier or requester | Q2 decision, Daniel Okafor |
| R8 | Never post, release, pay, or change vendor master or bank data | Daniel Okafor; IT security |
| R9 | Keep a reasoning trace per case for audit | Daniel Okafor (internal controls) |
| R10 | Non-EUR invoices: escalate as OTH | Q4 decision, Tomás Varga (added after demo 2027-01-15) |

## Guardrails

The agent never posts, releases or pays an invoice, never edits vendor master or bank data, never sends email (drafts only), never reads bank account fields, and never puts one supplier's prices or data in a message to another supplier. Critical errors are owned by `06 Acceptance criteria.md` (E1–E4).

## Evals plan

Real exceptions from the last 13 weeks, exported by Lena Ortiz, redacted by a script agreed with IT security (supplier names → SUPPLIER_x, people → PERSON_x, invoice and PO numbers → placeholders, no bank data exported). Originals stay in the ERP; the dataset stores a reference to a restricted index held by IT security. Labels by Lena Ortiz, checked by Tomás Varga. Dataset, graders and versions: `07 Golden dataset.md`.

## Security

IT security (reviewer: Hana Kim) informed 2026-12-10; early view: redacted copies only, EU data residency, service account with least privilege. Agreed redaction script and handling on 2027-01-12 (recorded in `07 Golden dataset.md` header). Access rights: `06 Acceptance criteria.md` AR1–AR5.

## Roles

| Role | Person | Time set aside |
|---|---|---|
| Business owner | see `01 Brief.md` | see `01 Brief.md` |
| Expert | see `01 Brief.md` | see `01 Brief.md` |
| Technical lead | Sam Becker (IT integration lead) | 2 days/week during Phase 3 |
| Risk or compliance | Daniel Okafor (finance controller, internal controls) — reviewer at G2, approver at G5 (resolved Q3) | 1 h/week |

## Timeline

Phase 2 by 2027-01-08 (G2) · Phase 3 by 2027-02-22 (G3, G4) · G5 target 2027-02-26 · rollout from 2027-03-08. (Actual dates: `00 Progress.md`.)

## Assumptions

See `01 Brief.md` Assumptions (A1–A5).

## Open questions

| ID | Question | Owner | Due | Status |
|---|---|---|---|---|
| Q1 | What are today's cycle time, touch time and error rate, and where do the numbers come from? | Priya Raman | 2026-12-18 | Resolved 2026-12-17 — see Baseline |
| Q2 | May the agent send supplier emails itself, or only draft them? | Daniel Okafor | 2027-01-06 | Resolved 2027-01-05 — drafts only (R7, HC1) |
| Q3 | Who represents risk and compliance at G2 and G5 (Full size)? | Priya Raman | 2026-12-20 | Resolved 2026-12-18 — Daniel Okafor |
| Q4 | How should non-EUR invoices be handled? (raised at prototype demo) | Tomás Varga | 2027-01-22 | Resolved 2027-01-19 — out of scope v1, escalate (R10) |
| Q5 | Can duplicates (DUP) ever move off 100 % human review? | Daniel Okafor | 2027-06-30 | **Open** — review after 3 months of live data (see `12 Rollout plan.md`) |
