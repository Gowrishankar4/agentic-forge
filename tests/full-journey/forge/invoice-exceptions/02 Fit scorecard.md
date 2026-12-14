# Fit scorecard — invoice-exceptions

> SIMULATED TEST. Fictional data.

## Simpler-fix test

| Process step | Fixed or judgment | Simpler fix that would do it (if any) |
|---|---|---|
| 1 ERP three-way match fails, exception created | fixed | Already plain code (ERP) |
| 2 Gather invoice, PO, goods receipt, contract price | fixed | Plain code (connectors) |
| 3 Compute price variance and check tolerance | fixed | Plain code / rules engine |
| 4 Exact-duplicate pre-screen (same supplier, number, amount) | fixed | Rules engine (ERP duplicate check exists but misses near-duplicates) |
| 5 Decide the real exception type (ERP code is often wrong) | judgment | — |
| 6 Decide the resolution for a price mismatch (contract clauses, buyer emails, freight) | judgment | — |
| 7 Find the requester for a missing PO (goods receipt, cost centre, email threads) | judgment | — |
| 8 Spot near-duplicates (re-numbered, resubmitted reminders) | judgment | Classic ML possible, but volume of duplicates (~40/week) too low to train well |
| 9 Draft email to supplier or requester | judgment | Single model call would do this step alone |
| 10 Apply resolution in ERP, send email | person | Stays with the AP clerk (see 06 Acceptance criteria HC1) |

Result: **mixed** — fixed code for steps 1–4, agent for steps 5–9, person for step 10.

## Technical fit (1–3 each, out of 15)

| Check | Score | Why |
|---|---|---|
| Orchestration | 3 | Tools and order differ per case (GR lookup for MPO, contract lookup for PM, history search for DUP) |
| Judgment | 3 | Reading contract clauses, email threads, deciding resolution |
| Steerability | 3 | Written procedure AP-PROC-12 rev. 3 and two experts |
| Verifiable output | 3 | Each case has a resolution code an expert can check |
| Definability | 2 | Start and end clear; "Other" (5 %) is loosely bounded |
| **Total** | **14 / 15** | |

## Business fit (1–3 each, out of 15)

| Check | Score | Why |
|---|---|---|
| Value | 3 | ~400 exceptions/week × ~18 min touch time (see 03 Requirement document, Baseline) |
| Volume | 3 | ~400/week |
| Error tolerance | 2 | Wrong payment is costly, but nothing is paid without a person (HC1) |
| Compensating controls | 3 | Clerk review, controller approval above EUR 10,000, payment-run checks |
| Durability | 3 | Exceptions will exist as long as POs and suppliers do |
| **Total** | **14 / 15** | |

## Readiness (0–1 each, out of 5)

| Check | Score | Missing — owner — date |
|---|---|---|
| Systems | 0 | ERP sandbox exists; no test mailbox for the email connector — Sam Becker (IT integration lead) — due 2027-01-08 (blocker B1) |
| Process knowledge | 1 | Written procedure AP-PROC-12 rev. 3 + two experts |
| Data access | 1 | Redacted historic cases can be provided |
| People | 1 | Owner Priya Raman; two experts, 4 h/week each |
| Security and compliance | 1 | IT security informed; early view: "redacted copies only, EU hosting" |
| **Total** | **4 / 5** | |

## Verdict — G1

- **Route:** Build
- **Reasons (two or three):** (1) Agent-shaped: five judgment steps that need tools in a case-dependent order; (2) strong fit 14/15 technical, 14/15 business; (3) readiness 4/5 — the one gap (test mailbox) has an owner and date and does not block Steps 02–05.
- **Approver and date:** Priya Raman, 2026-12-14 — "Build. Log the mailbox as a blocker." (TRANSCRIPT Step 01)
