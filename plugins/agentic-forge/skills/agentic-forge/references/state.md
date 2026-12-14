# The agent folder — shared state

One folder per agent holds everything. Any person or agent session continues from it. Default location: in the project, a folder named "forge" with one subfolder per agent, named after the agent (ask the user; a shared drive or another repository is fine).

## Creating the files

At the start, create only **00 Progress** and **00 Brief**. Create every other file from its template when its step starts. Files are named by the step that creates them, so the number always means the same thing:

| File in the agent folder | Template | Created at | Owns |
|---|---|---|---|
| 00 Progress | `templates/progress.md` | Start | Current step, **gate decisions**, next action, open questions list, blockers (B), agent version in use, evidence and commits. Read first, every session. |
| 00 Brief | `templates/brief.md` | Start | Name, idea, owner, experts, approvers, risk contact, size, location, assumptions (A) |
| 01 Fit scorecard | `templates/fit-scorecard.md` | Step 01 | Simpler-fix test, scores, size and sensitive-data note |
| 02 Requirement document | `templates/requirement-document.md` | Step 02 | Problem, current state, baseline, scope, requirements (R), guardrails, roles, timeline, open questions (Q) |
| 03 Architecture | `templates/architecture.md` | Step 03 | Current and target process, triggers, tools, decisions, escalation, roles |
| 04 Platform | `templates/platform.md` | Step 04 | Connectors, runtime, hosting, what is shared |
| 05 Acceptance criteria | `templates/acceptance-criteria.md` | Step 05 | Targets (AC), error types and weights (E), human checkpoints (HC), access rights (AR), business metrics (BM), criteria version and change log |
| 06 Agent build | `templates/agent-build.md` | Step 06 | Agent version, model version, where instructions, tools, skills and knowledge live, record of changes |
| 07 Golden dataset | `templates/golden-dataset.md` | Step 07 | Cases (C), graders, improvement and held-out sets, dataset version |
| 08 Improvement log | `templates/improvement-log.md` | Step 08 | Budget, end rule, rounds, test runs (Test 1, Test 2 …) |
| 09 Production checklist | `templates/production-checklist.md` | Step 09 | Production setup and smoke test |
| 10 Shadow scorecard | `templates/shadow-scorecard.md` | Step 10 | Shadow sample and grading against the current process |
| 11 Sign-off pack | `templates/signoff-pack.md` | Step 11 | The G5 summary: criteria against evidence, readiness |
| 12 Rollout plan | `templates/rollout-plan.md` | Step 11 (drafted for G5) | Rollout style, review taper, cutover, rollback |
| 13 Runbook | `templates/runbook.md` | Step 11 (owners named for G5) | Owners, checks, alerts, change process |

## IDs

| Prefix | Thing | Owner file |
|---|---|---|
| R | Requirement | 02 Requirement document |
| Q | Open question | 02 Requirement document |
| A | Assumption ("you decide") | 00 Brief |
| B | Blocker or risk | 00 Progress |
| AC | Accuracy target | 05 Acceptance criteria |
| E | Error type, with its weight | 05 Acceptance criteria |
| HC | Human checkpoint | 05 Acceptance criteria |
| AR | Access right | 05 Acceptance criteria |
| BM | Business metric | 05 Acceptance criteria |
| C | Golden case | 07 Golden dataset |
| Test n | Test or shadow run | 08 Improvement log |
| G | Gate decision | 00 Progress |

Improvement rounds are written "Round 3", never with a prefix, so they cannot be confused with requirements.

## One fact, one owner

Each fact lives in the file that owns it. Other files refer to it by its ID. Two files are **summaries**: the Progress file and the Sign-off pack. They may repeat a value only next to its ID and where it came from (for example "AC2 target 92 percent, result 94 percent in Test 14"). If a summary and the owner disagree, the owner is right and the summary is corrected.

After any change: update the owner, then every file that refers to that ID, then the Progress file (step, next action, gate status). If a change affects a passed gate, follow `references/gates.md`.

## Progress and commits

Every step row in the Progress file has: status, evidence (file, test number, version), and the commit or branch when the work is in a repository. When work was done but not committed, record what changed and which runs were made, and say it is not committed yet.

## Before ending a session

Update the Progress file so the next session can start from it alone: where things stand, the next action, who is waited on, the open question and blocker IDs, the agent version in use, and anything not yet written down.
