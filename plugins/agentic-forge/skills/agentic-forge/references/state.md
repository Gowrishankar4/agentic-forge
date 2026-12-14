# The agent folder — shared state

One folder per agent holds everything. Any person or agent session continues from it. Default location: `forge/AGENT-NAME/` in the project (ask the user; a shared drive or another repository is fine).

## Files and what each one owns

Create each file from the matching template in `templates/` when its step starts.

| File in the agent folder | Template | Owns |
|---|---|---|
| Progress | `templates/progress.md` | Current phase and step, gate status, next action, blockers, evidence and commits. Read first, every session. |
| Brief | `templates/brief.md` | Name, idea, owner, approvers, size, location |
| Fit scorecard | `templates/fit-scorecard.md` | Simpler-fix test, scores, route (G1) |
| Requirement document | `templates/requirement-document.md` | Problem, current state, baseline, scope, guardrails, roles, timeline, open questions |
| Architecture | `templates/architecture.md` | Current and target process, triggers, tools, decisions, escalation, roles |
| Platform | `templates/platform.md` | Connectors, runtime, hosting, what is shared |
| Acceptance criteria | `templates/acceptance-criteria.md` | Targets, critical errors and weights, human checkpoints, access rights, metrics, lock and change log (G2) |
| Golden dataset | `templates/golden-dataset.md` | Cases, graders, held-out set, version |
| Improvement log | `templates/improvement-log.md` | Budget, end rule, one row per round, G3 run |
| Production checklist | `templates/production-checklist.md` | Production setup and smoke test |
| Shadow scorecard | `templates/shadow-scorecard.md` | Live grading against the current process (G4) |
| Sign-off pack | `templates/signoff-pack.md` | Criteria against evidence, readiness, decision (G5) |
| Rollout plan | `templates/rollout-plan.md` | Rollout style, review taper, cutover, rollback |
| Runbook | `templates/runbook.md` | Owners, checks, alerts, change process |

Name the files in the folder with a number for order, for example 00 Progress, 01 Brief, 02 Fit scorecard.

## One fact, one owner

Each fact lives in the file that owns it. Other files refer to it by its ID (R1 for a requirement, AC1 for a criterion, E1 for an error type, C12 for a case, G2 for a gate). Never copy a fact into a second file.

After any change: update the owner, then every file that refers to that ID, then the Progress file (phase, next action, gate status). If a change makes a passed gate depend on something that changed, mark the gate "needs re-approval".

## Progress and git

Every step row in the Progress file has: status, evidence (file, run, version), and the git commit or branch when the work is in a repository. When work was done but not committed, record what changed and which runs were made, and say it is not committed yet.

## Before ending a session

Update the Progress file so the next session can start from it alone: where things stand, the next action, who is waited on, and anything not yet written down.
