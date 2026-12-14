# Phase 1 — Prioritize (Step 01)

Goal: decide whether this idea should become an agent now. Output: the Fit scorecard (`templates/fit-scorecard.md`) and a route. Ends at gate G1.

If the user brings a list of ideas, score each one quickly and rank them; take the top one into the full journey.

## Checkpoint A — Is it agent-shaped?

### First, the simpler-fix test

Walk the process step by step. For each step, ask whether a simpler fix does it well:

- plain code or a rules engine (fixed, repeatable logic),
- a single model call (one input, one output, no tools),
- an existing product or feature the team already has,
- a classic machine learning model or a solver (scoring, ranking, scheduling).

Mark each step "fixed" or "judgment". The result is one of:

- **Simpler fix** — every step is fixed, or one model call does the whole job. This result **overrides the scores below**: the route is Redirect.
- **Mixed** — some steps need judgment. The agent covers only the judgment steps; the fixed steps stay plain code. Score the fit below **for the judgment steps only**.
- **Agent** — most steps need judgment, tools and steering.

### Then score technical fit (1 = poor, 2 = partly, 3 = strong)

| Check | Question |
|---|---|
| Orchestration | Does the work need several steps and tools in an order that depends on the case? |
| Judgment | Does it need reading, weighing and deciding that rules cannot capture? |
| Steerability | Can experts describe how a good worker does it, in words? |
| Verifiable output | Can a person or a test tell a good result from a bad one? |
| Definability | Are the start, the end and the boundaries of the task clear? |

Orchestration and Judgment decide whether it is an agent at all; the other three decide whether it can be built well.

### And business fit (1 = poor, 2 = partly, 3 = strong)

| Check | Question |
|---|---|
| Value | Is the time, money or quality gain worth the effort? |
| Volume | Does the task happen often enough to matter? |
| Error tolerance | Is the cost of a wrong result bearable, or can it be caught? |
| Compensating controls | Are there reviews, limits or checks that catch mistakes? |
| Durability | Will this process still exist in a year? |

## Checkpoint B — Is it ready to build?

Score each 1 (in place), 0.5 (partly) or 0 (missing):

| Check | 1 | 0.5 | 0 |
|---|---|---|---|
| Systems | The systems to read and write are known **and** a test environment exists | Known, no test environment yet | Not known |
| Process knowledge | A written procedure exists (or experts commit to write one in Step 02) | Experts can explain it, nothing written | Neither |
| Data access | Real, redacted cases **and** test access to the systems are available | One of the two | Neither |
| People | A named business owner **and** experts with time set aside | One of the two | Neither |
| Security and compliance | Informed **and** an early view given | Informed, no view yet | Not informed |

Score the parts you know; a check nobody was asked about is marked "(inferred)" with the reason. Use "?" only when nothing about the check is known: it scores 0 and is listed as a gap to confirm.

## Route — checked in this order

1. Simpler-fix result is "simpler fix" → **Redirect**.
2. Orchestration or Judgment scores 1 → **Redirect** (a simpler fix will do the judgment that exists).
3. Value or Durability scores 1 → **Backlog**, with the reason.
4. Technical fit 11 or more **and** business fit 10 or more:
   - readiness 4 or more → **Build**;
   - readiness 3 or 3.5, **and** People and Process knowledge both score 1, **and** Systems and Security and compliance each score at least 0.5 → **Build**. Log each missing part as a blocker (B) with an owner: a test environment or test access is due before Step 06; an early security view is due before Step 05 (in Full the risk contact co-approves G2) and before any real case is collected in Step 07;
   - otherwise → **Delay**, listing every gap with an owner.
5. Otherwise → **Backlog**, saying which scores held it back.

These thresholds are a starting point; the G1 approver decides and may choose differently, with the reason recorded.

Ask one clickable question with the four routes, the recommended one first, plus "Other".

## Size and sensitive data

While scoring, note the size the risk rule gives (principle 6 of the skill: Full if it can move money, touch personal data, act for customers or change an audited control) and whether real cases contain personal or regulated data. Record both on the scorecard; they shape the rest of the journey.

## Quick check mode

For "is this agent-shaped?" — about two minutes:

1. Read the user's description first, then ask up to four questions, click-to-answer, using these option sets (skip any the user already answered). Ask Q1 on its own first, so the early exit can work; Q2–Q4 may go together:
   - **Q1 The work** (one answer): "How does the work vary from case to case?" — Same steps every time · Mostly the same, a few judgment calls · Varies: reading, deciding and several tools in a changing order · Other.
     If the answer is "Same steps every time", stop here: the route is Redirect (rule 1); mark the other checks "not scored".
   - **Q2 The value** (tick all that apply): Saves real time or money · Happens daily or more · Mistakes are caught by a later check · The process will still exist in a year · Other.
   - **Q3 People and knowledge** (tick all that apply): Written procedure · Experts with time set aside · A named business owner · Security or compliance has given an early view · Other (for example "security informed, no view yet").
   - **Q4 Systems and data** (tick all that apply): We know which systems it must use · A test environment exists · Real cases can be redacted and shared · Test access to the systems · Other.
2. Fill the scorecard from the answers:
   - Q1 → Orchestration and Judgment: "Same steps every time" = 1 and 1; "Mostly the same, a few judgment calls" = 2 and 2 (a mixed result); "Varies" = 3 and 3.
   - Q2 → Value, Volume, Compensating controls, Durability: ticked = 3, not ticked = 1, partly (said in "Other") = 2. If the user says they don't know, use "?".
   - Q3 and Q4 → the readiness checks, scored with the table above.
   - Steerability, Verifiable output, Definability and Error tolerance come from the description and the answers: mark them "(inferred)" with the reason.
   - Checks skipped by the early exit are marked "not scored".
3. Show in chat: the three totals, the simpler-fix result, the route and the two or three reasons that decided it. Keep the full scorecard for the file.
4. The verdict is **advisory**; a quick check has no approver. End with one clickable question for the next step:
   - **Build** → start the full journey (the scorecard becomes the Step 01 draft).
   - **Delay** → save the gaps with owners, and suggest a simpler interim fix if one exists.
   - **Redirect** → offer to outline the simpler fix.
   - **Backlog** → offer to save it with the reason.

To save a quick check (any route), ask for a working name, then create the agent folder with 00 Progress (G1 row status "advisory: ROUTE", next step and gaps as blockers) and 01 Fit scorecard. The Brief is added if the journey starts later.

## Gate G1

The G1 approver confirms the route. Record the route, the approver and the date in the Progress file's gate table; the Fit scorecard references it (`references/gates.md`).

When the gaps behind a Delay close, re-score readiness and record a new G1 row; the earlier row stays.
