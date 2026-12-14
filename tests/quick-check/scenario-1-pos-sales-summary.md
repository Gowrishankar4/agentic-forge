# Quick check test — Scenario 1: Nightly POS sales summary

- **Mode tested:** Quick check ("Is this agent-shaped?"), per `SKILL.md` line 31 and `references/phase-1-prioritize.md` lines 63–65
- **Question format used:** no built-in question tool in this simulation, so the fallback from `references/asking.md` line 17: one question per message, numbered options, recommended first, plus "Other — type your own"
- **How "(Recommended)" was chosen:** `references/asking.md` line 9, "Recommend the smallest option that fits". For questions about facts, the agent read "smallest" as the option that assumes the least (fixed steps, controls not yet in place). See Test result, issue 1.
- **Persona:** ops manager at a small retailer. The steps are the same every night and the data format never changes.

## User's opening message

> Is this agent-shaped? Every night we copy yesterday's sales totals from our POS export into a Google Sheet and email the store managers a summary.

## Simulated transcript

**Agent:**
Quick check: three short questions at most, then a verdict.

Question 1 of 3: Does anything about the job change from one night to the next?

1. **Nothing changes (Recommended).** Same export format, same steps, same email every night.
2. **Odd rows need fixing.** Someone sometimes corrects or interprets the data.
3. **Different each night.** Someone has to read the data and decide what to do.
4. **Other — type your own**

**User (persona):** 1. It's the same every night. The POS export has had the same columns for years.

---

**Agent:**
Question 2 of 3: What goes into the summary email?

1. **Fixed figures only (Recommended).** The same totals in the same layout each night.
2. **Figures plus commentary.** Someone writes why the numbers moved.
3. **Other — type your own**

**User (persona):** 1. Sales total per store, versus the same day last week. Same table every time.

---

**Agent:**
Question 3 of 3: If one night's summary is wrong, what does it cost?

1. **Little, fixed next day (Recommended).** Managers notice and it gets corrected.
2. **Wrong decisions in stores.** Staffing or ordering is based on it.
3. **Other — type your own**

**User (persona):** 1. Managers would spot a weird number and ask me about it. It's for information, not ordering.

---

**Agent (verdict message):**
Verdict: **Redirect**. You don't need an agent for this. A scheduled script will do it.

- Simpler-fix test: every step is fixed (export → paste into the Sheet → email a fixed table). Nothing needs judgment.
- Technical fit 10/15 (orchestration 1, judgment 1). Business fit 13/15. Readiness 4/5.
- Simpler fix: a scheduled job, such as a Google Apps Script time trigger or a nightly script, that loads the POS export, adds the rows to the Sheet and emails the templated table. First check whether your POS already has a scheduled email report, which would need no code.

Reasons: (1) every step follows fixed rules and the format never changes; (2) the email is a fixed table with no commentary, so no model call is needed; (3) a script is cheaper, faster and fully predictable for a task like this.

(The skill did not tell the agent to ask a follow-up after a Redirect verdict, so it asked none. See issues 4 and 5.)

## Fit scorecard (filled, shown here for the test; not saved, because the user did not ask to continue, per phase-1 line 65)

# Fit scorecard — Nightly POS sales summary (no working name; quick check)

### Simpler-fix test

| Process step | Fixed or judgment | Simpler fix that would do it (if any) |
|---|---|---|
| Export yesterday's sales from the POS | Fixed | POS scheduled export, or API pull by a script |
| Copy totals into the Google Sheet | Fixed | Apps Script / script import, append rows |
| Compare with the same day last week | Fixed | Sheet formula |
| Email store managers a summary table | Fixed | Apps Script MailApp / templated email; or the POS's built-in scheduled report |

Result: **simpler fix**: a scheduled script (or the POS's own scheduled report, if it has one).

### Technical fit (1–3 each, out of 15) — **10/15**

| Check | Score | Why |
|---|---|---|
| Orchestration | 1 | Steps and their order are the same every night (Q1) |
| Judgment | 1 | No reading or weighing; the table is fixed (Q2) |
| Steerability | 3 | Easy to describe in words (opening message) |
| Verifiable output | 3 | Totals can be checked exactly against the export |
| Definability | 2 | Start and end are clear (nightly run, email sent); scored 2, not 3, because how failures are handled (export missing) is not stated |

### Business fit (1–3 each, out of 15) — **13/15**

| Check | Score | Why |
|---|---|---|
| Value | 2 | Saves a short manual job every night; modest gain (inferred, not asked) |
| Volume | 3 | Every night |
| Error tolerance | 3 | Low cost; information only (Q3) |
| Compensating controls | 2 | Managers notice odd numbers (Q3); no formal check |
| Durability | 3 | Nightly reporting will still exist in a year (inferred) |

### Readiness (0–1 each, out of 5) — **4/5**

| Check | Score | Missing — owner — date |
|---|---|---|
| Systems | 1 | Known: POS export, Google Sheets, email. A test environment is not needed for a script |
| Process knowledge | 1 | Ops manager can explain it fully |
| Data access | 1 | The team already handles the export |
| People | 1 | Ops manager is the owner |
| Security and compliance | 0 | Not asked (unknown, scored 0 as "missing"). Not relevant to a Redirect |

### Verdict — G1

- **Route:** Redirect
- **Reasons:** (1) every step is fixed and the format never changes; (2) the output is a fixed table, so not even one model call is needed; (3) a scheduled script, or the POS's built-in scheduled report, does it more cheaply and predictably.
- **Approver and date:** not recorded. This is a quick check with no named approver and no saved file (see issue 6).

## Test result

- **Expected route:** Redirect
- **Actual route:** Redirect
- **Result:** **PASS**
- **Questions asked:** 3 (limit 3)
- **Time to verdict (estimate):** about 1.5–2 minutes (three one-click answers and a short verdict)

### Where the instructions were unclear, contradictory, missing or odd

1. **"(Recommended)" makes no sense for factual questions.** `references/asking.md` line 9: "The recommended option first, marked "(Recommended)". Recommend the smallest option that fits." All the examples (lines 22–29) are decisions. In a quick check, the questions are about facts only the user knows, such as "does anything change night to night?". Marking one fact "(Recommended)" leads the user. Here it nudged toward the expected answer, but in Scenario 2 it nudges toward the wrong one.
2. **The score sum hides that the task is not agent-shaped.** Technical fit came to 10/15 and business fit to 13/15, both respectable, even though the task is plainly not agent-shaped. Steerability, verifiable output and definability all score high for trivial deterministic jobs (`phase-1-prioritize.md` lines 26–28). Only the simpler-fix test (line 18) caught it. The verdict rules (lines 56–59) never say that the simpler-fix result overrides the scores, or that low Orchestration or Judgment should block an agent.
3. **No rule for readiness after a Redirect.** The skill says to fill the whole scorecard (line 65), but readiness is meaningless once the answer is Redirect. It doesn't say whether to score it, skip it or mark it n/a.
4. **No next step after Redirect.** `phase-1-prioritize.md` line 65 only says "offer to start the full journey if the verdict is Build". Nothing covers Redirect, such as offering to write the script spec, handing off to Agentic Prompt, or saving the result. `SKILL.md` line 61 ("Ask one clickable question when a decision is needed") and principle 8 (line 21, "then one question") suggest every message ends with a question, which conflicts with line 65.
5. **The G1 route question conflicts with the 3-question limit.** `phase-1-prioritize.md` line 61 says "Ask one clickable question with the four routes". Line 65 says "at most three clickable questions" for the quick check. It isn't clear whether the route question applies in quick check mode and whether it counts toward the three. The agent skipped it.
6. **G1 approver in quick check.** `templates/fit-scorecard.md` line 44 asks for "Approver and date", and `gates.md` line 19 says never "the team". The quick check has no approver and no Brief. The skill doesn't say whether a quick-check verdict is G1 or only advisory.
7. **"Unknown" versus "missing".** Readiness is "0 (missing) or 1 (in place)" (`phase-1-prioritize.md` line 42). Within three questions, some checks are never asked about. There's no "unknown" marker, so an unasked check reads as a gap.
8. **The scorecard has no name for a quick check.** The template title is "Fit scorecard — AGENT-NAME", but quick check mode skips the naming step in `SKILL.md` lines 39–41.
