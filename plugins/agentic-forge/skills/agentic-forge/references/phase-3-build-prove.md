# Phase 3 — Build, test and prove it in production (Steps 06–10)

Goal: a working agent that meets the locked criteria on real cases, first offline, then on live work without acting on it. Ends at gates G3 and G4.

## Step 06 — Build the prototype

Build a first version from the written procedure and the Requirement document: instructions, skills, tools and knowledge, wired to test systems. A few invented cases are fine to get it running. Demo it to the experts early. People react to a working demo faster than to a document; record their reactions as open questions or new cases for the golden dataset. Create the Agent build file (`templates/agent-build.md`): agent version 0.1, the model version, and where each part lives. Every later change raises the agent version there.

## Step 07 — Create the tests

Follow `references/testing.md` to build the golden dataset and the graders. In short: real, redacted cases only; inputs frozen as the agent sees them; the same mix of case types as real work; a reason for every expected answer; an improvement set and a held-out set big enough to test each target; a version number; graders that come straight from the locked criteria, weighted by the cost of each error type.

## Step 08 — Improvement rounds

Improve the agent until it meets the criteria. Each round, in order:

1. Run the improvement set (never the held-out set).
2. Read the traces of the failures, not only the score.
3. Group the failures by type; fix the most common type first.
4. Change one thing: instructions, a tool, a skill or knowledge.
5. Rerun the improvement set to catch regressions.
6. Log the round in the improvement log (`templates/improvement-log.md`): test number, agent version, score per case type, critical errors, main failure types, the change, regressions.

Sometimes the expected answer was wrong. Fix it only with an expert's agreement, record why, and raise the dataset version.

**Budget and end rule.** Agree both before the first round, for example: at most 15 rounds, or end when two rounds in a row raise the lowest-scoring case type by less than one percentage point. Runs cost time and money. Reruns forced by a criteria change or by new shadow cases are logged but do not count against the round budget. When the budget runs out without meeting the criteria, stop and ask the approver: change the scope, add capability, or return to Phase 2.

## Gate G3 — tests pass

Run the held-out set once, on the agent version you intend to ship. G3 passes when every accuracy target is met (with the case count shown per type), there are no critical errors, and the regression list is empty. Record the test number in the improvement log and the decision in the Progress gate table. If G3 is not passed, follow the retry rule in `references/testing.md`.

## Step 09 — Set up production

Fill `templates/production-checklist.md`: connectors, runtime and agent promoted to production; production access, integrations and triggers; user interface; access controls matching the Access rights in the criteria; logging and cost limits. Run a smoke test on a handful of real cases and record the result.

## Step 10 — Shadow mode

Run the agent on live cases **without acting on its outputs**. The current process continues as normal.

1. Agree the plan first (`templates/shadow-scorecard.md`): how long shadow mode runs, and a **graded sample** per case type, at least 30 cases per type or all of them if fewer. Estimate the expert hours this needs and check them against the time set aside in the Brief; grading every case is rarely possible.
2. Experts grade the agent's outputs and the current process's results on the same rubric, for the sampled cases.
3. Every agent error becomes a new golden case (redacted), with its reason: about one in five goes to the held-out set (`references/testing.md`).
4. Keep improving in rounds as in Step 08. Each change raises the agent version and reruns the improvement set.
5. Before G4, run the held-out set once on the release version.

## Gate G4 — shadow pass

G4 passes when the graded sample meets the locked criteria, with zero critical errors, the held-out run on the release version meets the G3 conditions, and the agent matches or beats the current process on every business metric marked **measurable in shadow**. Metrics marked **confirmed in rollout** are recorded as a projection with a check in the first rollout stage, and listed as an open risk (B). Record the decision in the Progress gate table.
