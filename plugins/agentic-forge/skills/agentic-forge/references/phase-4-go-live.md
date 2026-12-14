# Phase 4 — Go live (Step 11)

Goal: a sign-off that is almost mechanical, because the criteria were agreed in Phase 2 and the evidence gathered in Phase 3. Ends at gate G5.

## Step 11 — Finalize the go-live sign-off

Fill `templates/signoff-pack.md`:

1. **Criteria against evidence.** One row per locked criterion: target, result in evals (G3), result in shadow mode (G4), pass or fail, and where the evidence lives.
2. **Changes since lock.** Every approved change to the criteria, with approver, date and reason.
3. **Open risks.** Known failure types, their weight, and the control that catches them.
4. **Operations ready.** All must be yes:
   - a named operations owner,
   - a specific rollback trigger (what number or event stops the agent),
   - a trained team that knows how to watch, correct and stop the agent,
   - current governance documents (procedure, risk record, access list).
5. **One decision owner.** Name the single person who decides go or no-go.

## Common blockers

- No single decision owner — several people can say no and none can say yes. Ask the business owner to name one.
- Operations not ready — no owner, no rollback trigger, or no trained team.
- Out-of-date governance documents — the written procedure no longer matches the target process.

Flag each blocker in the Progress file with an owner and a date as soon as it appears, not at sign-off.

## Gate G5 — go-live sign-off

Show the pack summary in five lines: criteria met (count of total), critical errors (must be zero), shadow result against the current process, rollback trigger, operations owner. Ask the decision owner for go or no-go. Record the decision, the name and the date.
