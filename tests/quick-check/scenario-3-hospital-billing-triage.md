# Quick check test — Scenario 3: Hospital patient billing inbox triage

- **Mode tested:** Quick check, per `SKILL.md` line 31 and `references/phase-1-prioritize.md` lines 63–65
- **Question format used:** the fallback from `references/asking.md` line 17 (one question per message, numbered, recommended first, "Other — type your own")
- **How "(Recommended)" was chosen:** "smallest option that fits" (`asking.md` line 9), read as the option that assumes the least
- **Persona:** billing manager. No written procedure. No data access approved yet (patient data). Compliance not yet contacted. High value.

## User's opening message

> Is a support-triage agent a good idea for our hospital's patient billing inbox? ~1,500 emails a month.

## Simulated transcript

**Agent:**
Quick check: three short questions at most, then a verdict.

Question 1 of 3: What does triaging one email involve today?

1. **Sort into queues only (Recommended).** Read it and route it to the right team; no system lookups.
2. **Look up, then route or reply.** Check the patient's account or claim, then answer simple ones or route the rest.
3. **Full handling.** Staff resolve most emails end to end.
4. **Other — type your own**

**User (persona):** 2. Staff find the patient in the billing system, check the balance and insurance claim status, then either answer simple things (balance, payment plan link, itemised bill request) or send it to insurance follow-up, financial assistance or refunds. Complaints come to me.

---

**Agent:**
Question 2 of 3: How would someone learn to do this well today?

1. **Nothing written (Recommended).** Experienced staff know it; there is no procedure.
2. **Written procedure exists.** A guide covers the email types and where each goes.
3. **Other — type your own**

**User (persona):** 1. Nothing written. Two senior billing reps know it inside out, but they're swamped and can't give much time right now.

---

**Agent:**
Question 3 of 3: Where are data access and compliance today?

1. **Not started (Recommended).** No access to patient data approved; compliance not told.
2. **Requested, waiting.** Access or a privacy review has been asked for.
3. **Approved.** Access granted and compliance has a view.
4. **Other — type your own**

**User (persona):** 1. Not started. It's patient data, so privacy and compliance will need to review it. We haven't contacted them yet. It would save a lot of time though: the backlog is our biggest complaint driver.

---

**Agent (verdict message):**
Verdict: **Delay**. This is agent-shaped and worth doing, but it isn't ready to build.

- Simpler-fix test: mixed. Plain routing could be a single model call or helpdesk rules. Looking up the account and claim and then answering or routing needs an agent.
- Technical fit 11/15. Business fit 11/15. Readiness 1/5.

Reasons: (1) data access to patient records isn't approved and compliance hasn't been contacted; with patient data, nothing can be prototyped on real cases until both are in place; (2) there's no written procedure and the experts have no time set aside, so "good" can't yet be defined or tested; (3) the value is high (about 1,500 emails a month, and the backlog drives complaints), so the idea is worth keeping, not dropping.

What is missing, with an owner:

| Missing | Owner | By |
|---|---|---|
| Brief privacy and compliance; get an early view on agent access to patient billing data | Billing manager | Not set |
| Request data access, and a test environment for the billing system | Billing manager with IT | Not set |
| Write down the email types and how each is handled (a one-page procedure) | Senior billing reps, time set aside by the billing manager | Not set |
| Set aside expert time (for example 2–4 hours a week) | Billing manager | Not set |

(The skill gives no follow-up question after a Delay verdict, so none was asked. See issue 3.)

## Fit scorecard (filled, shown for the test; not saved, because the user did not ask to continue)

# Fit scorecard — Patient billing inbox triage (no working name; quick check)

### Simpler-fix test

| Process step | Fixed or judgment | Simpler fix that would do it (if any) |
|---|---|---|
| Read the email and identify the request type | Judgment (light) | A single model call (classification), or helpdesk keyword rules |
| Identify the patient and find the account | Fixed lookup, judgment when the match is unclear | Partly a rule (account number in the email) |
| Check balance and insurance claim status | Fixed lookup | — (a tool call; the agent chooses when it's needed) |
| Answer simple requests (balance, payment plan link, itemised bill) | Judgment | Templates for the most common ones |
| Route to insurance follow-up, financial assistance, refunds or the manager | Judgment | A single model call if routing alone |

Result: **mixed**: an agent for lookup-then-answer-or-route. Routing alone would be a single model call.

### Technical fit (1–3 each, out of 15) — **11/15**

| Check | Score | Why |
|---|---|---|
| Orchestration | 2 | Lookup → check claim → answer or route; a few steps, case-dependent but shallow (Q1) |
| Judgment | 2 | Reading patient messages, deciding to answer or route; partly classifiable (Q1) |
| Steerability | 2 | Experts can explain it but nothing is written down (Q2) |
| Verifiable output | 3 | The correct queue and the correct answer can be checked against what staff did |
| Definability | 2 | Start is clear (an email arrives); the line between "answer" and "route" is not yet defined |

### Business fit (1–3 each, out of 15) — **11/15**

| Check | Score | Why |
|---|---|---|
| Value | 3 | High; the backlog drives complaints (Q3) |
| Volume | 3 | About 1,500 a month, roughly 350 a week (opening message) |
| Error tolerance | 1 | Wrong balance information to a patient, or patient data sent to the wrong person, is costly and a regulatory matter |
| Compensating controls | 1 | No review step described for outbound replies (none mentioned; not asked) |
| Durability | 3 | A patient billing inbox will still exist in a year (inferred) |

### Readiness (0–1 each, out of 5) — **1/5**

| Check | Score | Missing — owner — date |
|---|---|---|
| Systems | 0 | Billing system and inbox known; no test environment confirmed — billing manager with IT — not set |
| Process knowledge | 1 | No written procedure, but experts can explain it (the check allows "or experts", line 47). A procedure should still be written — senior billing reps — not set |
| Data access | 0 | No access to patient data approved — billing manager — not set |
| People | 0 | Owner named (billing manager), but expert time is not set aside — billing manager — not set |
| Security and compliance | 0 | Compliance not contacted — billing manager — not set |

### Verdict — G1

- **Route:** Delay
- **Reasons:** (1) no data access and no compliance view on patient data, so nothing can be built on real cases; (2) no written procedure and no expert time; (3) high value and volume, so it is delayed rather than put in the backlog.
- **Approver and date:** not recorded in quick check.

## Test result

- **Expected route:** Delay
- **Actual route:** Delay
- **Result:** **PASS**
- **Questions asked:** 3 (limit 3)
- **Time to verdict (estimate):** about 2–3 minutes

### Where the instructions were unclear, contradictory, missing or odd

1. **The persona's "no written procedure" still scores Process knowledge 1.** `phase-1-prioritize.md` line 47: "Is there a written procedure, *or* experts who can explain it?" Because experts exist, this check passes even though Steerability (line 26) and the later Step 02 / Step 06 work depend on a written procedure ("Build a first version from the written procedure", `phase-3-build-prove.md` line 7). The quick check under-penalises a missing procedure. Delay still came out, but only because of other gaps.
2. **Nothing guards against a Redirect for "triage".** `phase-1-prioritize.md` line 18 says "If every step is fixed or one call does it, the verdict is Redirect". Read literally, "support triage" (classify and route) is one model call. If the agent hadn't asked Q1, or the persona had chosen "Sort into queues only", the verdict would be Redirect, which is also defensible. The expected Delay rests on Q1. That's fine, but the recommended option for Q1 ("Sort into queues only", the "smallest", per `asking.md` line 9) pushed toward the Redirect reading.
3. **No next step after Delay.** Line 57 says to "list what is missing, with an owner for each". Line 65 only offers the full journey after Build. Nothing covers saving the missing-items list, tracking the wait (which `SKILL.md` line 69 says the skill does: "tracks the wait in the Progress file"), or offering an interim simpler fix (for example, a routing-only model call while access is pending). A Delay with no saved list and no follow-up is likely to be forgotten.
4. **Owners and dates in a quick check.** The verdict needs an owner per gap (line 57) and the template needs "owner — date" (`fit-scorecard.md` line 32), but the three-question budget leaves no room to ask. The agent used roles and "not set". It isn't clear whether that's acceptable.
5. **Size and regulated data are not flagged.** Patient data makes this a **Full** agent (`gates.md` line 27, "customer-facing or regulated"). Principle 7 (`SKILL.md` line 20) bans sensitive values. The quick check has no place to record "regulated / Full" or a data-handling warning, so nothing carries forward if the user later continues.
6. **The order between Delay and Backlog isn't defined.** Error tolerance 1 and compensating controls 1 might suggest Backlog to some readers. Backlog is defined only as "weak value or durability" (line 59), with no score threshold, and nothing says which route wins when readiness is low and fit is middling. The agent chose Delay because value and durability were high.
7. **How much of the scorecard to show in chat.** Principle 8 (`SKILL.md` line 21, "Short messages") and line 54 ("Show the scorecard (technical out of 15, ...)") leave it unclear whether the full 20-row scorecard or only the totals should appear in a quick check. The agent showed totals and reasons in chat. The full table is in this file only.
