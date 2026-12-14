# 13 Runbook — agent name

- **Technical lead:** (named before G5)
- **Expert lead:**
- **Operations owner:** (the technical lead unless named here)
- **Owners named on:**

## Regular checks

| Check | How often | Who | Threshold |
|---|---|---|---|
| Sampled case review on the rubric | | | |
| Quality drift | | | |
| Cost per case | | | |
| Volume | | | |

## Every change (instructions, tools, skills, knowledge, model version)

1. Raise the agent version in 06 Agent build; run the improvement set, and the held-out set for big changes.
2. No new critical errors, no open regressions.
3. Record the run and the change in the improvement log.
4. Release through the normal release process.

## When the business process changes

Update the written procedure and the agent's instructions together, and add golden cases for the change.

## Incidents
(What to do when the rollback trigger fires; who to call.)
