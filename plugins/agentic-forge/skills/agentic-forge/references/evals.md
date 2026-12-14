# Evals — golden dataset, graders, versions

The evals turn the locked acceptance criteria into a test the agent can pass or fail. Record everything in `templates/golden-dataset.md`.

## The golden dataset

- **Real cases.** Take them from real work: ideally snapshots of production systems, served to the agent through test connectors that return the snapshot. Invented cases only for the first prototype; replace them as real ones arrive.
- **Redacted.** Remove or replace personal data, account numbers and secrets before a case enters the dataset. Store a reference to where the original lives, not the original. Agree the handling of sensitive data with security before collecting.
- **Frozen inputs.** Save each input exactly as the agent sees it, so a rerun tests the agent and not a changed input.
- **Real proportions.** Match the mix of case types in real work; add extra rare-but-critical cases and mark them as such.
- **A reason per label.** Every expected result says why it is right, in one line, and who confirmed it.
- **Held-out set.** Keep about one case in five aside. Never use it during improvement rounds; run it only for gate G3 and after big changes.
- **Versioned.** Give the dataset a version. Any added case, removed case or corrected answer raises it and is logged.

How many cases: start with 30–50 for a prototype, grow toward a few hundred as shadow mode adds real errors.

## Graders

Write one grader per acceptance criterion, in words in the golden dataset file:

- what is checked (field, decision, wording, action taken),
- how (exact match, a rule, or an expert or model judgment against a rubric),
- pass and fail examples,
- the **weight**: the cost of getting it wrong. Critical errors carry a weight high enough that one failure fails the run.

The run score is the weighted pass rate per case type, plus the count of critical errors (which must be zero).

## Model-graded checks

When a judgment check is graded by a model, give it the rubric and the pass and fail examples, spot-check its grades against an expert on a sample, and record the agreement rate. Do not use it for critical errors without expert review.

## Regressions

After every change, compare case by case with the previous run. A case that passed before and fails now is a regression; list it in the improvement log. A gate cannot pass with open regressions.

## Model upgrades and changes after launch

Every change to instructions, tools, skills, knowledge or the model version reruns the full set (and the held-out set for big changes) before release. See `references/phase-5-sustain.md`.
