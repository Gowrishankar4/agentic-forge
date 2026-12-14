# Testing — golden dataset, graders, runs

The tests turn the locked acceptance criteria into a test the agent can pass or fail. Record cases and graders in the golden dataset file, runs in the improvement log.

## Two sets, always named

- **Improvement set:** the cases used in every improvement round.
- **Held-out set:** cases never used while improving. Run only for gate G3, before G4 on the release version, and for big changes after launch.

## The golden dataset

- **Real cases.** Take them from real work: ideally snapshots of production systems, served to the agent through test connectors that return the snapshot. Step 06 may use a few invented cases to get a prototype running; from Step 07 on, the dataset holds real cases only.
- **Redacted.** Remove or replace personal data, account numbers and secrets before a case enters the dataset. Store a reference to where the original lives, not the original. Agree the handling of sensitive data with security before collecting.
- **Frozen inputs.** Save each input exactly as the agent sees it, so a rerun tests the agent and not a changed input.
- **Real proportions.** Match the mix of case types in real work; add extra rare-but-critical cases and mark them as such.
- **A reason per label.** Every expected result says why it is right, in one line, and who confirmed it.
- **Error types possible.** For each case, list the error types (E IDs) a wrong answer could be. Weights are looked up from the acceptance criteria, never copied.
- **Versioned.** Any added case, removed case or corrected answer raises the dataset version and is logged.

## Size of the held-out set

A target is only meaningful if enough held-out cases test it. Aim for **at least 10 held-out cases per case type**, and at least 20 where the target is 95 percent or higher. Start with 30–50 improvement cases for a prototype and grow toward a few hundred as shadow mode adds real errors.

When a case type has fewer held-out cases than that, say so at the gate: report the count next to the result (for example "5 of 5, 5 cases only") and treat it as indicative. With n cases, one failure moves the rate by 100 ÷ n points. The approver may pass G3 on an indicative result only with the reason recorded; otherwise add held-out cases first.

## Graders

Write one grader per acceptance criterion in the golden dataset file:

- what is checked (field, decision, wording, action taken),
- how (exact match, a rule, or an expert or model judgment against a rubric),
- a pass example and a fail example,
- which error type (E ID) a failure counts as.

## The score

For each case type: **weighted pass rate = sum of the weights of the checks passed ÷ sum of the weights of all checks**, across the cases of that type. A critical error anywhere fails the whole run, whatever the rate.

Example: three cases, each with one check of weight 1 (wrong reason code) and one of weight 3 (wrong approve-or-hold decision). Two cases pass both; one passes the reason code but fails the decision. Rate = (4 + 4 + 1) ÷ 12 = 75 percent.

## Model-graded checks

When a judgment check is graded by a model, give it the rubric and the pass and fail examples, spot-check its grades against an expert on a sample, and record the agreement rate. Do not use it alone for critical errors.

## Regressions

After every change, compare the improvement set case by case with the previous run. A case that passed before and fails now is a regression; list it in the improvement log. A gate cannot pass with open regressions.

## When G3 is not passed

Record "not passed" with the reason, go back to improvement rounds on the improvement set, and fix the failure types the held-out run showed. A held-out set may be used for **at most three gate attempts** (G3 or the run before G4) that fail; after the third failure it has shaped the agent too much: refresh it with new real cases (from shadow mode or fresh work) before the next attempt. Runs after launch for big changes do not count toward this limit.

## New cases after G3

Cases added from shadow mode or after launch: put about one in five into the held-out set, the rest into the improvement set. Before G4, run the held-out set once more on the release version. It must meet the same conditions as G3 (every target, zero critical errors, no open regressions); if it does not, G4 is not passed and the work goes back to improvement rounds.

## Changes after launch

Every change to instructions, tools, skills, knowledge or the model version runs the improvement set, and the held-out set for big changes, before release. See `references/phase-5-sustain.md`.
