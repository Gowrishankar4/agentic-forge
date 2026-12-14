# Gates, approvals and the change rule

## The five gates

| Gate | After | Passes when | Evidence |
|---|---|---|---|
| G1 | Step 01 | The approver confirms a route: Build, Delay, Redirect or Backlog | Fit scorecard |
| G2 | Step 05 | Design approved and acceptance criteria locked | Requirement document, architecture, platform, criteria marked LOCKED |
| G3 | Step 08 | The held-out set meets every target, zero critical errors, no open regressions | A held-out run (test number) |
| G4 | Step 10 | The graded shadow sample meets the criteria, the business metrics measurable in shadow match or beat the current process, and the held-out run on the release version meets the G3 conditions | Shadow scorecard, held-out test number |
| G5 | Step 11 | The decision owner says go | Sign-off pack, with the rollout plan and runbook owners drafted |

## Recording a decision

The **gate table in the Progress file owns every gate decision**: the gate, the decision, the approver's name (a person, never "the team"), the date, and the evidence (file and test number or version). Other files point to it ("see Progress G2") instead of copying it.

Status values: not started · in progress · passed · not passed (date, reason) · needs re-approval · sent back (to which step). For G1, also record the route; a saved quick check is recorded as "advisory" with its route until an approver confirms it.

An approval counts when it is written in the gate table and comes from the approver's own words, either in the conversation or in a written record the user names (an email or meeting minutes, with its date or reference). Never record an approval on someone's behalf without one of these.

## Lite and Full

Size by risk (principle 6 of the skill): **Full** if the agent can move money, touch personal data, act for customers or change an audited control; otherwise **Lite**.

- **Lite:** the user may approve every gate; Step 04 can be one paragraph; the shadow period can be short. Gates are never skipped.
- **Full:** named approvers per gate; the risk or compliance contact co-approves G2 (critical errors and access rights) and G5; full shadow mode.

## The change rule (after G2)

Locked criteria change only like this:

1. Write the proposed change: the ID, from what to what, and why.
2. **Approval:** the G2 approver approves. If the G2 approver is the one who asked for the change, a second person also approves: the business owner, or the G5 decision owner if that is the same person. In Lite, when one person holds every role, they may approve alone; record that it was a self-approval. In Full, any change to a critical error, a target or the access rights also needs the risk or compliance contact.
3. On approval: add a row to the change log in the Acceptance criteria file and raise the criteria version.
4. **Dataset:** if the change alters what a correct answer is, update the affected expected results with an expert's agreement, record why, and raise the golden dataset version.
5. **Gates to pass again** (only gates already passed):
   - a target (AC), error type or weight (E), or grader → G3 and G4;
   - an access right (AR) → Step 09 is rechecked, then G4;
   - a human checkpoint (HC) or business metric (BM) → G4.
   Set each to "needs re-approval". G2 itself is not reopened; the change-log row is its record. After G5, follow the runbook's change process instead.
6. Rerun the affected tests before the gates are passed again.

Moving a target to make a failing run pass is not allowed without this process. Say so plainly if asked.

## When a gate is not passed

Record "not passed" with the date and reason in the gate table, say what must change and in which step, and continue from there. G3 has its own retry rule in `references/testing.md`.

## Going back

Any gate can send the work back to an earlier step. Record "sent back", the step, and why, in the Progress file.
