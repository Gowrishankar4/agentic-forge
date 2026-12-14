# Architecture — invoice-exceptions

> SIMULATED TEST. Fictional.

## Current process

1. ERP three-way match fails; exception lands in the AP queue with an ERP code. (ERP)
2. AP clerk picks the oldest exception. (person)
3. Clerk opens invoice PDF, PO and goods receipt in the ERP. (person)
4. Clerk decides the real type; the ERP code is wrong in about 1 case in 8. (person)
5. PM: clerk computes the variance by hand, checks the contract price list on the shared drive, decides: approve within tolerance, request credit note, or ask the buyer. (person)
6. MPO: clerk searches the mailbox and asks colleagues to find the requester; emails the requester or the supplier. (person)
7. DUP: clerk searches the ERP by supplier and amount; if found, holds the invoice. (person)
8. OTH: clerk forwards to the senior AP specialist. Bank-detail changes go to the fraud check. (person)
9. Clerk writes the email from the shared AP mailbox. (person)
10. Clerk records the resolution code and releases or holds. (person)
11. Senior AP specialist approves variances above tolerance; controller approves above EUR 10,000. (person)

## Target process

Rethought: research moves to the agent and fixed code; the clerk becomes the reviewer; the duplicate check runs on **every** exception, not only those coded as duplicates.

1. New exception in the ERP queue starts a run (polled every 15 min). — **fixed code**
2. Fetch the case pack: invoice text, PO lines, goods receipt, contract price, supplier's invoices of last 18 months. — **fixed code** (tools)
3. Duplicate pre-screen on exact matches. — **fixed code**
4. Near-duplicate review (re-numbered, resubmitted, reminder copies). — **agent judgment**
5. Decide the real exception type. — **agent judgment**
6. PM: variance and tolerance check (tolerance per `06 Acceptance criteria.md` E2). — **fixed code** (`check_price_tolerance`, added Round 2)
7. PM: choose the resolution from contract clauses, buyer emails, freight terms. — **agent judgment**
8. MPO: find the requester (goods receipt, cost-centre owner list, mailbox). — **agent judgment**
9. OTH and non-EUR: write a short summary and escalate. — **agent judgment**
10. Draft the email to supplier or requester (not sent). — **agent judgment**
11. Write the recommendation card (type, resolution, evidence links, reasoning, draft) to the exception's ERP comment and assign to the review queue. — **fixed code**
12. AP clerk reviews, edits or rejects, then applies in ERP and sends the email. — **person**
13. Escalations: above tolerance → senior AP specialist; above EUR 10,000 → controller; bank-detail change → fraud check. — **person**

## Triggers

Event: new or re-opened exception in the ERP queue (polled every 15 min). Person: a clerk can press "re-run" on a card after adding information.

## Tools

| Tool | Task it performs | System behind it | Reads or writes |
|---|---|---|---|
| get_exception_case | Returns the frozen case pack for one exception | ERP | Reads |
| get_goods_receipt | Returns received quantities and receiver (added Round 4, agent v0.4) | ERP | Reads |
| get_contract_price | Returns contract price and clauses for a supplier item | Contract price list | Reads |
| check_price_tolerance | Computes variance and tests it against tolerance (fixed code; added Round 2, agent v0.2) | none (code) | — |
| find_prior_invoices | Lists the supplier's invoices of last 18 months with lines and PO | ERP | Reads |
| find_requester | Cost-centre owner and goods receiver for a PO/cost centre (owner list added Round 5, agent v0.5) | ERP + cost-centre owner list | Reads |
| search_ap_mailbox | Finds threads about an invoice or PO | Email (shared AP mailbox) | Reads |
| create_email_draft | Saves a draft in the shared AP mailbox; cannot send | Email | Writes (drafts only) |
| write_recommendation | Writes the card to the ERP comment field and assigns the review queue | ERP | Writes (comment + queue only) |

## Decision points

| Decision | Inputs | Who or what decides |
|---|---|---|
| Real exception type | Case pack, ERP code | Agent |
| Within tolerance? | Variance, tolerance (E2) | Fixed code |
| PM resolution | Variance, contract clauses, buyer emails | Agent; clerk confirms (HC1) |
| Requester | GR, cost-centre owner, mailbox | Agent; clerk confirms |
| Duplicate? | Prior invoices, lines, PO | Fixed rule + agent; clerk confirms hold (HC4) |
| Release or hold in ERP | Card | Person only (R8) |

## Escalation

| When | Hand to | How |
|---|---|---|
| Variance above tolerance | Senior AP specialist (Lena Ortiz's team) | Card flagged "above tolerance" in queue |
| Amount above EUR 10,000 | Finance controller (Daniel Okafor) | Existing ERP approval workflow |
| Bank-detail change request | Senior AP specialist + fraud check | Card flagged "possible fraud"; agent drafts nothing to the supplier |
| Non-EUR, credit note without reference, unclear | AP specialist queue | Card with summary |
| Agent cannot finish (tool error, time limit) | AP clerk queue | Card "not prepared" with reason |

## Roles

One agent; no specialist sub-agents (case types share the same tools and case pack; splitting would add hand-offs without benefit).
