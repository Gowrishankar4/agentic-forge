# Quick check test — Scenario 2: Accounts payable invoice exceptions

- **Mode tested:** Quick check, per `SKILL.md` line 31 and `references/phase-1-prioritize.md` lines 63–65
- **Question format used:** the fallback from `references/asking.md` line 17 (one question per message, numbered, recommended first, "Other — type your own")
- **How "(Recommended)" was chosen:** "smallest option that fits" (`asking.md` line 9), read as the option that assumes the least
- **Persona:** AP lead at a mid-size manufacturer. A written procedure exists. Experts can give 4 hours a week. Redacted historic cases are available. The security team is already informed. Errors are caught by a payment approval step.

## User's opening message

> Should this be an agent? Our accounts payable team handles about 400 supplier invoice exceptions a week — price mismatches, missing purchase orders, duplicate invoices. Someone checks the ERP, emails the supplier or buyer, and decides to approve, hold or reject.

## Simulated transcript

**Agent:**
Quick check: three short questions at most, then a verdict.

Question 1 of 3: How does your team usually settle an exception?

1. **Fixed rules decide (Recommended).** For example, a price difference under 2% is always approved.
2. **Rules plus judgment.** Check the ERP, ask people, weigh their replies, then decide.
3. **Mostly judgment.** Each case is different and needs an experienced clerk.
4. **Other — type your own**

**User (persona):** 2. The ERP already auto-approves small tolerances and blocks exact duplicates. What reaches us needs judgment: checking PO and receipt history, chasing the buyer or supplier, and reading what they say back. Anything we approve still goes through the payment approval run, so mistakes usually get caught there.

---

**Agent:**
Question 2 of 3: Can your experts explain how a good clerk decides?

1. **Not written down yet (Recommended).** Experts know it but there's no procedure.
2. **Written procedure exists.** A desk procedure or policy covers the exception types.
3. **Written, plus expert time.** Procedure exists and experts can set time aside.
4. **Other — type your own**

**User (persona):** 3. We have a written exceptions procedure. My two senior clerks can give about 4 hours a week between them. I own this.

---

**Agent:**
Question 3 of 3: Where do real cases and security stand today?

1. **Not started yet (Recommended).** No case data pulled, security not told.
2. **Cases ready, security not told**
3. **Both in place.** Redacted cases available and security informed.
4. **Other — type your own**

**User (persona):** 3. We have a few hundred redacted historic exceptions with the final decision recorded. Security knows about it and asked us to bring them the design. I don't know if there's an ERP test environment; IT would know.

---

**Agent (verdict message):**
Verdict: **Build**. This is agent-shaped and largely ready.

- Simpler-fix test: mixed. The ERP's rules already handle tolerances and exact duplicates. An agent fits the rest: investigate in the ERP, email the buyer or supplier, read the replies, then recommend approve, hold or reject.
- Technical fit 14/15. Business fit 14/15. Readiness 4/5 (gap: no confirmed ERP test environment).

Reasons: (1) the work after the ERP's rules is multi-step, the order depends on the case, and it needs judgment on people's replies; (2) about 400 cases a week, with a written procedure and labelled historic cases to test against; (3) the payment approval step catches errors, so the risk is bearable while trust builds.

Question: Start the full journey now?

1. **Yes, start Phase 1 (Recommended).** Set up the agent's folder and save this scorecard.
2. **Not now.** Keep the verdict only; nothing is saved.
3. **Other — type your own**

**User (persona):** 1.

*(The test stops here. The next step would be `SKILL.md` lines 39–41: name, owner, approvers, size and folder, then saving this scorecard as file 02.)*

## Fit scorecard (filled; would be saved, because the user chose to continue)

# Fit scorecard — AP invoice exceptions (working name not yet asked)

### Simpler-fix test

| Process step | Fixed or judgment | Simpler fix that would do it (if any) |
|---|---|---|
| Price difference within tolerance | Fixed | ERP tolerance rule (already in place) |
| Exact duplicate invoice | Fixed | ERP duplicate check (already in place) |
| Near-duplicate (different invoice number, same amount, date and supplier) | Judgment | Partly a rule; confirming needs reading the documents |
| Price mismatch over tolerance: check PO, contract price, receipt history | Judgment | — (needs ERP lookups chosen by case) |
| Missing PO: find the buyer, ask for a PO or a reason | Judgment | — (email out, read reply) |
| Email supplier or buyer and interpret the reply | Judgment | — |
| Decide approve, hold or reject | Judgment | — |
| Payment approval run | Fixed (person) | Existing control; stays |

Result: **mixed**: the agent handles the steps marked judgment above (the exceptions after the ERP's rules); the ERP's rules and the payment approval step stay as they are.

### Technical fit (1–3 each, out of 15) — **14/15**

| Check | Score | Why |
|---|---|---|
| Orchestration | 3 | ERP lookups, outbound email, waiting for a reply, then a decision. The order depends on the exception type (opening message, Q1) |
| Judgment | 2 | Real judgment on replies and near-duplicates, but part of the work is rule-like (Q1) |
| Steerability | 3 | A written exceptions procedure exists (Q2) |
| Verifiable output | 3 | Approve, hold or reject can be compared with the recorded historic decisions (Q3) |
| Definability | 3 | Starts when the ERP raises an exception; ends at a decision. The three exception types are named (opening message) |

### Business fit (1–3 each, out of 15) — **14/15**

| Check | Score | Why |
|---|---|---|
| Value | 3 | About 400 cases a week. At 10–15 minutes each (inferred, not asked) that is roughly 65–100 staff hours a week |
| Volume | 3 | About 400 a week (opening message) |
| Error tolerance | 2 | A wrong approval means overpayment, a wrong reject hurts supplier relations. Bearable because it is caught (Q1) |
| Compensating controls | 3 | Payment approval step after the decision (Q1) |
| Durability | 3 | Invoice exceptions will still exist in a year (inferred) |

### Readiness (0–1 each, out of 5) — **4/5**

| Check | Score | Missing — owner — date |
|---|---|---|
| Systems | 0 | ERP and email known; no confirmed ERP test environment. Owner: AP lead to ask IT. Date: not set (quick check did not ask) |
| Process knowledge | 1 | Written exceptions procedure (Q2) |
| Data access | 1 | Redacted historic cases with decisions (Q3). Agent read access to the ERP not yet requested; scored 1 on the case data (see issue 2) |
| People | 1 | AP lead is the owner; two senior clerks, about 4 hours a week (Q2) |
| Security and compliance | 1 | Security informed and asked to see the design (Q3); treated as an early view |

### Verdict — G1

- **Route:** Build
- **Reasons:** (1) multi-step work whose order depends on the case, with judgment on replies, beyond what the ERP's rules cover; (2) high volume with a written procedure and labelled real cases to evaluate against; (3) errors are caught by the existing payment approval step.
- **Approver and date:** not recorded in quick check. To be recorded at G1 once the Brief names the G1 approver.

## Test result

- **Expected route:** Build
- **Actual route:** Build
- **Result:** **PASS, with a caveat.** Build depends on a lenient reading of two compound readiness checks. A strict reading gives readiness 2–3/5 and the route **Delay** (issue 2).
- **Questions asked:** 3 before the verdict (limit 3), plus 1 after the verdict (the offer to continue, `phase-1-prioritize.md` line 65)
- **Time to verdict (estimate):** about 2.5–3.5 minutes (the persona typed fuller answers on Q1 and Q3)

### Where the instructions were unclear, contradictory, missing or odd

1. **"(Recommended)" points the wrong way on factual questions.** `asking.md` line 9 says to recommend "the smallest option that fits". For Q2 and Q3 the smallest options were "Not written down yet" and "Not started yet", both false for this persona. The persona had to click away from the recommendation. A less engaged user might accept it and be routed to Delay. A quick check should either mark no option as recommended on fact-finding questions, or recommend the agent's best guess from the opening message.
2. **The readiness checks are compound but scored 0/1.** `phase-1-prioritize.md` lines 46–50:
   - Systems: "Do we know which systems ... *and* do test environments exist?"
   - Data access: "real, redacted cases *and* access to the systems"
   - People: "a named business owner, *and* experts with time set aside"
   - Security: "been told, *and* is there an early view?"

   Here Data access is half true (cases yes, ERP access not requested) and Security is arguably half true ("bring us the design"). Strict scoring gives Systems 0, Data 0, Security 0 → readiness 2/5 → Delay. Lenient scoring gives 4/5 → Build. The route flips on a reading the skill doesn't settle. Suggested fix: allow 0 / 0.5 / 1, or split each into single-fact checks, or say "score 1 if the main item is in place and log the rest as a gap".
3. **"Mixed" has no route.** `templates/fit-scorecard.md` line 8 offers "mixed (agent for steps …)", but the routes in `phase-1-prioritize.md` lines 56–59 only cover "agent-shaped" (Build/Delay) and "a simpler fix does it" (Redirect). Most real processes are mixed (`SKILL.md` line 14 says so). The agent had to assume that mixed counts as agent-shaped for the judgment part.
4. **"Strong fit" has no threshold.** Build needs "agent-shaped, strong fit, readiness 4–5" (line 56). "Strong fit" isn't defined for the two /15 scores. 14 and 14 is obviously strong, but 9/15 with readiness 5 matches no route at all.
5. **Three questions can't cover 15 checks.** That's 10 fit checks plus 5 readiness checks. Value, durability, error tolerance and test environments were never asked. They came from volunteered text or were inferred. The skill doesn't say which checks to ask about first, or how to mark inferred scores. That clashes with principle 3, "Evidence or it did not happen" (`SKILL.md` line 16). Suggested fix: name the three highest-yield questions (process shape / judgment; procedure and experts; data, systems and security) and require an "inferred" tag on unasked scores.
6. **No multi-select.** The readiness check is naturally a "tick what is in place" question. `asking.md` lines 16–17 allow only single-choice answers in the fallback ("one number or their own words"), which forced the bundled options in Q3.
7. **What "start the full journey" repeats is unclear.** `SKILL.md` line 32 says the full journey runs "from Phase 1", and line 31 says to offer it after Build. It isn't clear whether Phase 1 is redone (re-asking the fit questions) or the quick-check scorecard is carried in as the Step 01 output and only G1 approval is added. Also, line 65 ("Save the scorecard only if the user wants to continue") requires a folder that doesn't exist yet. Saving has to wait until after the Brief questions in `SKILL.md` lines 40–41.
8. **Owners for gaps.** The template's readiness column is "Missing — owner — date", but the quick check has no question budget to get names or dates. The agent used a role ("AP lead to ask IT") and "date not set".
