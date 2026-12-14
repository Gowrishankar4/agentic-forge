# Phase 5 — Sustain (Steps 12–13)

Goal: roll the agent out safely and keep it good after launch. Both steps are **drafted before G5** (`references/phase-4-go-live.md`) and **carried out after it**.

## Step 12 — Plan the rollout

Fill `templates/rollout-plan.md`. Ask one clickable question for the rollout style:

- **By case type** (Recommended) — start with the case types that did best in shadow mode, add others as they prove themselves.
- **Time-boxed pilot** — one team or region for a fixed period, then decide.
- **All at once** — only for low-risk agents with strong shadow results.

Then plan:

- **Business metrics marked "confirmed in rollout":** measure them in the first stage and compare with the G4 projection.
- **Human review:** keep it on every case at first; reduce it step by step as trust is earned, with the rule for each step written down (for example: after 500 cases with no critical error, review one case in ten).
- **Cutover:** what happens to cases already in progress on the day.
- **Rollback trigger:** the specific number or event that stops the agent, and who pulls it.
- **Training and change:** what changes in people's day, why, and where they go with questions.

## Step 13 — Maintain the agent

Fill `templates/runbook.md`. Name two owners **before launch**: a technical lead and an expert lead.

Bring the agent into the normal release process:

- **Sampled checks:** experts review a regular sample of live cases on the shadow rubric.
- **Regression tests on every change:** instructions, tools, skills, knowledge and model upgrades all run the improvement set (and the held-out set for big changes) before release, with a new agent version in the Agent build file.
- **Alerts:** quality drift (score on sampled cases falls), cost drift (cost per case rises), and volume spikes.
- **Keep the procedure and the instructions in step:** when the business process changes, update the written procedure and the agent's instructions together, and add cases for the change.
- **Grow the golden dataset:** every real error found after launch becomes a new case.

## A repeatable process is an output too

Besides the agent, the journey leaves reusable parts: the fit scorecard, connectors, runtime, test set, criteria framework, runbooks, and a team that knows the method. At the end, list them in the Progress file so the next agent starts faster.
