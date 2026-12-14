# Phase 4 — Go live (Step 11)

Goal: a sign-off that is almost mechanical, because the criteria were agreed in Phase 2 and the evidence gathered in Phase 3. Ends at gate G5.

## First: draft the rollout plan and name the runbook owners

G5 needs a rollback trigger, a trained team and named owners, and those come from Steps 12 and 13. So before the sign-off pack, follow `references/phase-5-sustain.md` to **draft** the rollout plan (style, review taper, cutover, rollback trigger, training plan) and the runbook (technical lead and expert lead, checks, alerts). They are carried out after G5.

## Step 11 — Finalize the go-live sign-off

Fill `templates/signoff-pack.md`:

1. **Criteria against evidence.** One row per AC, critical E, HC, AR and BM ID: target, result in tests (test number), result in shadow mode, pass or fail. This file is a summary: quote each value with its ID and where it came from; the owning files stay the truth.
2. **Changes since lock.** Every approved change to the criteria, with approver, date and reason.
3. **Open risks.** Known failure types, their weight, and the control that catches them.
4. **Operations ready.** All must be yes:
   - a named operations owner (the runbook's technical lead unless the runbook names someone else),
   - a specific rollback trigger (from the rollout plan draft),
   - a trained team, or a training date before the first rollout stage (from the rollout plan draft),
   - current governance documents (procedure, risk record, access list).
5. **One decision owner.** Name the single person who decides go or no-go.

## Common blockers

- No single decision owner — several people can say no and none can say yes. Ask the business owner to name one.
- Operations not ready — no owner, no rollback trigger, or no trained team.
- Out-of-date governance documents — the written procedure no longer matches the target process.

Flag each blocker in the Progress file with an owner and a date as soon as it appears, not at sign-off.

## Gate G5 — go-live sign-off

Show the pack summary in five lines: criteria met (count of total), critical errors (must be zero), shadow result against the current process, rollback trigger, operations owner. Ask the decision owner for go or no-go (in Full, with the risk or compliance contact). Record the decision in the Progress gate table. A no-go is recorded as "not passed" with the reason and what must change.
