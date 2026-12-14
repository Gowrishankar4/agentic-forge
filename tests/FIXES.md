# Fixes after round 1

Round 1 found 39 issues (11 in quick check, 28 in the full journey, 6 high severity). Each was fixed in the skill before release. Round 2 (`tests/round-2/`) re-checks every one.

## High severity

| Issue | Fix | Where |
|---|---|---|
| I-14 G5 needed rollout and runbook outputs that came after it | Step 11 now drafts the rollout plan and names runbook owners first; Steps 12–13 are planned before G5 and carried out after | SKILL.md phase table, phase-4-go-live, phase-5-sustain, state |
| I-13 Change rule allowed self-approval, ignored risk and dataset | Requester can't approve alone; business owner co-approves; Full needs risk/compliance for targets, critical errors, access; dataset relabelled and versioned; defined which gates reopen (G3, G4) | gates |
| I-10 Held-out set too small; no rule for failed G3 | At least 10 held-out cases per case type (20 for ≥95 % targets), counts shown at the gate; failed G3 → back to rounds, max two more held-out runs, then refresh | evals, phase-3 |
| I-16 G4 asked for metrics shadow mode can't measure | Business metrics marked "measurable in shadow" or "confirmed in rollout"; the latter projected at G4, checked in rollout stage 1, logged as a risk | phase-2, phase-3, phase-5, templates |
| I-07 "One fact, one owner" broken by the skill's own templates | Progress owns gate decisions; Progress and Sign-off pack declared summaries that quote values only with ID and source; owner wins on conflict | state, gates, templates |
| I-03 Sizing by audience, Lite recommended for a finance-control agent | Size by risk: Full if it can move money, touch personal data, act for customers or change an audited control; recommend Full when unsure | SKILL.md principle 6, asking, gates, brief |

## Medium and low

| Issue | Fix |
|---|---|
| Q1, I-23 Readiness checks combined two facts | Readiness scored 1 / 0.5 / 0 with a definition for each level |
| Q2 "(Recommended)" on fact questions | Recommendations only on decisions; fact questions show "(from what you said)" instead |
| Q3 "Mixed" had no route; simpler fix didn't override scores | Simpler fix overrides scores; mixed scores only the judgment steps; Orchestration or Judgment of 1 → Redirect |
| Q4 No thresholds or order | Route rules 1–5 checked in order, with numbers (starting point; approver decides) |
| Q5 Three questions can't cover fifteen checks | Three standard quick-check questions; unasked scores marked "(inferred)"; unknown "?" listed as a gap |
| Q6 No next step after Redirect, Delay, Backlog | A next-step question for each route |
| Q7 Quick check vs G1 unclear | Quick-check verdict is advisory; continuing carries the scorecard into Step 01 and G1 decides |
| Q8 No multi-select fallback | "Tick all that apply" with several numbers |
| Q9 Process knowledge passed with nothing written | 1 only with a written procedure (or a commitment to write one in Step 02) |
| Q10 Size and sensitive data not recorded | "Size and sensitive data" section in the scorecard |
| Q11 Minor scorecard points | Working name used as agent name; owner or role allowed; chat shows totals and reasons only |
| I-01 File numbers clashed with step numbers | Files named by the step that creates them (00 Progress, 00 Brief, 01 … 13) |
| I-02 Create all files at once or per step | Start creates only Progress and Brief; others when their step starts |
| I-04 Brief fields not asked at start | Start questions cover idea, who asked, experts and time, risk contact; business owner approves the Brief |
| I-05 Four routes + Other didn't fit | "Other" is an extra line that doesn't count toward the four options |
| I-06 Three homes for assumptions | One home: Brief assumptions with A IDs, marked where used |
| I-08 Missing ID prefixes | Full ID table: R, Q, A, B, AC, E, HC, AR, BM, C, RUN, G; rounds written "Round n" |
| I-09 "Full set" ambiguous | "Improvement set" and "held-out set" everywhere |
| I-11 Weighted pass rate undefined | Formula and worked example |
| I-12 One error type per case | "Error types possible" list; weights looked up, not copied |
| I-15 No no-go status; routes not shown | "not passed (date, reason)" status; G1 route column |
| I-17 Shadow grading unrealistic | Graded sample (≥30 per type), expert hours checked against the Brief |
| I-18 New shadow cases and held-out | One in five to held-out; held-out run on the release version before G4 |
| I-19 Nothing owned the agent version | New 06 Agent build file; every change raises the version |
| I-20 Approvals only "in the conversation" | Also a named written record (email or minutes, with date) |
| I-21 No risk/compliance field | Added to the Brief and start questions; co-approves G2 and G5 in Full |
| I-22 Quality baseline unmeasurable in Step 02 | Quality measured later on the shadow rubric |
| I-24 "Free text first" meaningless with a click tool | 2–3 suggestions plus "Other" |
| I-25 "Point" undefined in the end rule | Percentage point on the lowest-scoring case type; forced reruns outside the budget |
| I-26 Open questions not in Progress | Open questions line (Q IDs) in Progress |
| I-27 Staff names vs "no personal data" | No personal data about customers, suppliers or cases; staff names only for roles and approvals |
| I-28 Invented cases timing | Step 06 may use a few invented cases; Step 07 real cases only |

# Fixes after round 2

Round 2 confirmed 34 of the 39 round-1 issues fully resolved, 4 partly, and found 13 new ones (2 high). Fixed before round 3:

| Issue | Fix |
|---|---|
| N-01 (high) A well-prepared case missing only a test environment was delayed | Readiness 3–3.5 with People and Process knowledge both at 1 → Build, with the missing parts logged as blockers due before Step 06 |
| N-02 (high) The readiness question had seven items, more than any format allows | Quick check now has up to four questions with fixed option sets; every question has at most four options plus "Other"; longer lists are split by topic |
| N-03 First two quick-check questions bundled facts with no options | Canonical option sets for the work, value, people and knowledge, and systems and data questions |
| N-04, I-13 Change rule in Lite; HC, AR, BM changes reopened nothing | Lite self-approval allowed and recorded; per-ID list of which gates reopen; after G5 the runbook's change process applies |
| N-05 Saved quick check had no home | Saving asks for a working name and creates 00 Progress (advisory route, gaps as blockers) and 01 Fit scorecard |
| N-06 Held-out run before G4 had no pass condition | Same conditions as G3; failure means G4 not passed; the three-attempt limit counts failed gate attempts only |
| N-07 No early exit | "Same steps every time" ends the quick check with Redirect |
| N-08 Operations owner missing from the runbook | Field added; defaults to the technical lead |
| N-09 Indicative held-out results at G3 | Approver may pass on an indicative result only with the reason recorded |
| N-10 Resuming a delayed agent | Re-score readiness and add a new G1 row when gaps close |
| N-11 Half-known readiness checks | Score the parts you know; "?" only when nothing is known |
| N-12, I-06, I-07 Roles and assumptions duplicated in the requirement document | Names and assumptions live only in the Brief; the requirement document lists role responsibilities |
| N-13 Round-1 agent folder uses old file names | Labelled as round-1 output in `tests/README.md` |

# Fixes after round 3

Round 3 verdict: **ready to release** — 15 of 16 open items resolved, all three scenarios route correctly (Redirect, Build, Delay), no high-severity issues. Its medium findings were fixed before release:

| Issue | Fix |
|---|---|
| M-1 (rest of N-06) G4 condition omitted the held-out run | G4 condition in the gates table and Phase 3 now includes the held-out run on the release version |
| M-2 Build with readiness 3–3.5 could skip security or unknown systems | Also requires Systems and Security at least 0.5; security view due before Step 05 and before real cases are collected |
| M-3 No mapping from quick-check answers to scores | Explicit mapping for Q1 and Q2; Value asked directly; unticked = no, "don't know" = "?" |
| M-4 Root README out of date | Sizing by risk, fact-question example without a recommendation, test history updated |
| M-5 SKILL.md told every question to mark a recommendation | Decisions only; fact questions mark none |
| Low: question tool asking all four at once | Q1 asked alone first so the early exit works |
| Low: "advisory" status and "not scored" marker | Added to the gate statuses and the scorecard |
