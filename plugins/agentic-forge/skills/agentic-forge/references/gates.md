# Gates, approvals and the change rule

## The five gates

| Gate | After | Passes when | Evidence |
|---|---|---|---|
| G1 | Phase 1 | A route is chosen: Build, Delay, Redirect or Backlog | Fit scorecard |
| G2 | Phase 2 | Design approved and acceptance criteria locked | Requirement document, architecture, platform plan, criteria marked LOCKED |
| G3 | Step 08 | Held-out set meets every target, zero critical errors, no open regressions | Eval run on the held-out set |
| G4 | Step 10 | Live cases meet the criteria and match or beat the current process | Shadow scorecard |
| G5 | Step 11 | The decision owner says go | Sign-off pack |

## Recording an approval

Every gate records, in the owning file and in the Progress file:

- the gate and the decision,
- the approver's name (a person, never "the team"),
- the date,
- the evidence it was based on (file and run or version).

An approval given in conversation counts only once it is written down this way. Never record an approval on someone's behalf without their words in the conversation.

## Lite and Full

- **Lite** (solo or internal, low risk): the user can approve every gate themselves; Step 04 can be one paragraph; shadow mode can be short. Gates are never skipped.
- **Full** (customer-facing or regulated): named approvers per gate, risk and compliance at G2 and G5, full shadow mode.

## The change rule (after G2)

Locked criteria change only like this:

1. Write the proposed change: what, from what to what, and why.
2. Ask the G2 approver to approve the change.
3. On approval, record it in the change log of the Acceptance criteria file with name and date, and raise the criteria version.
4. Rerun the evals that the change affects; a passed gate that depended on the old value must be passed again.

Moving a target to make a failing run pass is not allowed without this process. Say so plainly if asked.

## Going back

Any gate can send the work back to an earlier phase. Record why, and what must change, in the Progress file.
