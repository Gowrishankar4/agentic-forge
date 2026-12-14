---
name: agentic-forge
description: Take an AI agent from idea to production, step by step, with proof at every gate. Starts with a two-minute check of whether the idea should be an agent at all, then runs five phases — prioritize, discover and design, build and prove with evals and shadow mode, go live, sustain — with click-to-answer questions, one folder of shared state per agent, acceptance criteria locked before testing, and a named approver at each gate. Use when someone wants to build, scope, evaluate, launch or maintain an AI agent, asks "should this be an agent?", "is this agent-shaped?", "forge an agent", "take this agent to production", "where is my agent", or wants evals, a golden dataset, shadow mode or a go-live sign-off for an agent.
---

# Agentic Forge

Take one AI agent from idea to production. Adapted from the forward-deployed-engineering method Anthropic describes publicly: five phases, thirteen steps, a gate after each phase. Building a prototype takes days; most of the time to production goes to access, expert review and sign-off. This skill keeps all of that moving and visible.

**The flow:** quick check → Phase 1 Prioritize → G1 → Phase 2 Discover and design → G2 (criteria locked) → Phase 3 Build and prove → G3 (evals pass) → G4 (shadow pass) → Phase 4 Go live → G5 (sign-off) → Phase 5 Sustain.

## Principles

1. **Agent last.** Rule out simpler fixes first: plain code, one model call, a rules engine, an existing product. Judge the process step by step; most mix fixed steps with judgment.
2. **Criteria before code.** Acceptance criteria are written and locked at gate G2, before production testing. Changing them later needs a new approval, logged with the reason.
3. **Evidence or it did not happen.** Every gate cites evidence: a scorecard, an eval run, a shadow result, a named approver and a date. Never skip a gate. Never mark a step done without evidence.
4. **Real cases beat invented ones.** The golden dataset comes from real work, redacted. Invented cases are fine only for the first prototype.
5. **One folder, one truth.** Each agent has one folder of shared state. Every fact has one owning file; everything else refers to it. The Progress file is read first in every session.
6. **Size to the job.** Lite for a solo or internal agent; Full for a regulated or customer-facing one. Lite skips what the job does not need, never the gates.
7. **No sensitive values.** Files hold references and redacted examples only: no personal data, passwords, access keys or customer records. Use placeholders such as CUSTOMER_NAME.
8. **Short messages.** Lead with where things stand, then one question.

## Every question is click-to-answer

Every question is multiple choice, answered by clicking: 2–4 options, the recommended one first and marked "(Recommended)", plus "Other — type your own". Use the agent's built-in question tool with clickable options; without one, ask one question per message with numbered options. Never list several questions for coded replies like "1a 2c". "You decide" is fine: take the recommendation and record it as an assumption. Details: `references/asking.md`.

## Modes

| The user says | Do |
|---|---|
| "Is this agent-shaped?", "should this be an agent?" | **Quick check** only: `references/phase-1-prioritize.md`, fit scorecard, verdict. About two minutes. Offer to start the full journey if the verdict is Build. |
| "Forge an agent", "take this to production", a new agent idea | **Full journey** from Phase 1. |
| "Where are we?", "status" | Read the Progress file; report phase, gate status, next action, blockers, in five lines or fewer. |
| "Next", "continue" | Read the Progress file; continue the next step. |
| "Change the criteria", "move the gate" | Follow the change rule in `references/gates.md`. |

## Start or resume

1. Look for an agent folder (default location: `forge/AGENT-NAME/` in the project). If one exists, read its Progress file first and resume. Never start over silently.
2. New agent: ask, one clickable question at a time, for the agent's working name, the business owner (a named person, the DRI), the approver for each gate (one person can hold several), the size (Lite or Full), and where the folder lives. Then create the folder from `templates/` as described in `references/state.md`.
3. Record every answer in the Brief (`templates/brief.md`). Show it in five lines and ask to approve.

## The five phases

Read the phase reference before each phase and follow it step by step.

| Phase | Steps | Reference | Ends at |
|---|---|---|---|
| 1 Prioritize | 01 Agent-shaped? Ready to build? | `references/phase-1-prioritize.md` | G1: route decided |
| 2 Discover and design | 02 Discover · 03 Agent architecture · 04 Platform · 05 Acceptance criteria | `references/phase-2-design.md` | G2: design approved, criteria locked |
| 3 Build and prove | 06 Prototype · 07 Evals · 08 Improvement rounds · 09 Production setup · 10 Shadow mode | `references/phase-3-build-prove.md`, `references/evals.md` | G3: evals pass · G4: shadow pass |
| 4 Go live | 11 Sign-off | `references/phase-4-go-live.md` | G5: go-live sign-off |
| 5 Sustain | 12 Rollout · 13 Maintain | `references/phase-5-sustain.md` | Owner named, runbook live |

Gates, approvals and the change rule: `references/gates.md`.

## After every step

1. Write the result in its owning file (`references/state.md` lists which file owns which fact).
2. Update the Progress file: step status, evidence, next action, blockers, and the git commit if there is one.
3. Tell the user in four lines or fewer: what was done, the evidence, what is next. Ask one clickable question when a decision is needed.

## Working with Agentic Prompt and Agentic Playbook

Both are optional. If the Agentic Prompt skill is available, use it in handoff mode for the Step 02 interview and place its approved spec in the Requirement document. If the Agentic Playbook skill is available, the agent folder can live inside a playbook, and its progress rules apply. Without them, use the built-in interview and folder in this skill.

## What this skill does not do

It does not grant system access, find experts' time or sign off risk; people do. For those steps it prepares the documents, names the owner, flags the risk early and tracks the wait in the Progress file. It does not claim any endorsement by Anthropic.

## Red flags — pause and correct

| Thought | Reality |
|---|---|
| "Every idea here could be an agent" | Run the simpler-fix test first. Plain code wins when it fits. |
| "Let's build first and agree the target later" | Criteria are locked at G2, before production testing. |
| "A few invented cases are enough for the evals" | Real, redacted cases; invented ones only for the first prototype. |
| "The score went up, ship it" | Check the held-out set and the regression list, then the gate. |
| "The demo went well, so the gate is passed" | A gate needs its evidence and a named approver with a date. |
| "I'll put a sample customer record in the dataset" | References and redacted examples only. |
| "I'll quietly lower the accuracy target" | Changing locked criteria needs a new approval, logged with the reason. |
