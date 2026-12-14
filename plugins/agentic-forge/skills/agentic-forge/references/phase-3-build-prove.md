# Phase 3 — Build, evaluate and prove it in production (Steps 06–10)

Goal: a working agent that meets the locked criteria on real cases, first offline, then on live work without acting on it. Ends at gates G3 and G4.

## Step 06 — Build the prototype

Build a first version from the written procedure and the Requirement document: instructions, skills, tools and knowledge, wired to test systems. Demo it to the experts early. People react to a working demo faster than to a document; record their reactions as open questions or new cases for the golden dataset. Note what was built and where in `templates/progress.md` (git commit when there is one).

## Step 07 — Create the evals

Follow `references/evals.md` to build the golden dataset and the graders. In short: real, redacted cases; inputs frozen as the agent sees them; the same mix of case types as real work; a reason for every expected answer; a held-out set; a version number; graders that come straight from the locked criteria, weighted by the cost of each error type.

## Step 08 — Improvement rounds

Improve the agent until it meets the criteria. Each round, in order:

1. Run the full set (not the held-out cases).
2. Read the traces of the failures, not only the score.
3. Group the failures by type; fix the most common type first.
4. Change one thing: instructions, a tool, a skill or knowledge.
5. Rerun the full set to catch regressions.
6. Log the round in `templates/improvement-log.md`: score per case type, top failure types, the change, regressions.

Sometimes the expected answer was wrong. Fix it only with an expert's agreement, record why, and raise the dataset version.

**Budget and end rule.** Agree both before the first round (for example: at most 15 rounds, or stop when two rounds in a row gain less than one point). Runs cost time and money. When the budget runs out without meeting the criteria, stop and ask the approver: change the scope, add capability, or return to Phase 2.

## Gate G3 — evals pass

Run the held-out set once. G3 passes when every accuracy target is met, there are no critical errors, and the regression list is empty. Record the run, the approver and the date.

## Step 09 — Set up production

Fill `templates/production-checklist.md`: connectors, runtime and agent promoted to production; production access, integrations and triggers; user interface; access controls matching the Access rights in the criteria; logging and cost limits. Run a smoke test on a handful of real cases and record the result.

## Step 10 — Shadow mode

Run the agent on live cases **without acting on its outputs**. The current process continues as normal.

1. Experts grade the agent's outputs and the current process's results on the same rubric (`templates/shadow-scorecard.md`).
2. Every agent error becomes a new case in the golden dataset (redacted), with its reason.
3. Keep improving in rounds as in Step 08, rerunning the full set after each change.

Agree in advance how long shadow mode runs or how many cases it needs (for example, two weeks or 200 cases).

## Gate G4 — shadow pass

G4 passes when the agent meets the locked criteria on live cases and matches or beats the current process on the business metrics. Record the scorecard summary, the approver and the date.
