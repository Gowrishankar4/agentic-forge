<p align="center"><img src="assets/logo.png" alt="Agentic Forge" width="560"></p>

# Agentic Forge

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**Take an AI agent from idea to production, step by step, with proof at every gate.**

Building an agent prototype now takes days. Getting it into production takes much longer, and most of that time goes to access, expert review and sign-off, not code. Agentic Forge turns the method Anthropic's forward deployed engineers describe in [How Anthropic's engineers turn ideas into AI agents](https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents) into a skill your agent runs with you: five phases, thirteen steps, a gate after each phase.

```
quick check ─► 1 Prioritize ─► G1 ─► 2 Discover & design ─► G2 (criteria locked)
            ─► 3 Build & prove (evals ─► improvement rounds ─► shadow mode) ─► G3 ─► G4
            ─► 4 Go live ─► G5 (sign-off) ─► 5 Sustain (rollout, runbook)
```

## Why use it — in plain words

- **Don't build the wrong agent.** A two-minute check tells you whether the idea should be an agent at all, or whether plain code or one model call would do.
- **Agree on "good" before you build.** Acceptance criteria are written with the business owner and risk, then locked, so the bar doesn't move.
- **Prove it, don't demo it.** A golden dataset of real, redacted cases, improvement rounds with a budget, then shadow mode on live work.
- **Sign-off becomes simple.** Every gate has evidence and a named approver, so go-live is almost mechanical.
- **Pick up where anyone left off.** One folder per agent holds the shared state; any session reads the Progress file first.
- **Every question is click-to-answer**, with your own answer always allowed.

## Install

**Claude apps** — find **Agentic Forge** in the Claude directory and add it.

**Claude Code**
```bash
/plugin marketplace add Gowrishankar4/agentic-forge
/plugin install agentic-forge@agentic-forge
```

**Other agents with a skills folder** (Cursor, Codex, Gemini CLI…) — copy `plugins/agentic-forge/skills/agentic-forge` into the agent's skills folder.

## Use

| Say | What happens |
|---|---|
| *"Is this agent-shaped? We triage 400 supplier invoices a week…"* | Quick check: simpler-fix test, fit scorecard, verdict — about two minutes |
| *"Forge an agent for invoice exception handling"* | The full journey, phase by phase, gate by gate |
| *"Where are we?"* | Phase, gate status, next action, who you're waiting on |
| *"Next"* | Continues from the Progress file |

*Illustrative example:*

```text
┌ How does the work vary from case to case?
│ ○ Same steps every time
│ ○ Mostly the same, a few judgment calls
│ ● Varies: reading, deciding and several tools in a changing order (from what you said)
│ ○ Other…
└ > Varies
…
Fit: technical 13/15 · business 12/15 · readiness 2.5/5
Simpler-fix test: steps 1–2 are plain rules; steps 3–5 need judgment → agent for 3–5.
Missing: real redacted cases (owner: Priya, AP lead) · security not yet informed.
Route (advisory)?  ● Delay until data access is granted (Recommended)  ○ Build anyway  ○ Redirect  ○ Backlog
```

## What it keeps — one folder per agent

| File | Owns |
|---|---|
| Progress | Phase, gates, next action, blockers, evidence, commits — read first every session |
| Brief | Name, idea, owner, approvers, size |
| Fit scorecard | Simpler-fix test, technical and business fit, readiness, route (G1) |
| Requirement document | Problem, current state, baseline metrics, scope, guardrails, roles |
| Architecture | Current and target process, triggers, tools, decisions, escalation |
| Platform | Connectors, runtime, hosting, what's shared |
| Acceptance criteria | Targets, critical errors and weights, human checkpoints, access, metrics — locked at G2 |
| Golden dataset | Real redacted cases, graders, held-out set, version |
| Improvement log | Budget, end rule, one row per round, G3 run |
| Production checklist | Promotion and smoke test |
| Shadow scorecard | Agent vs current process on the same rubric (G4) |
| Sign-off pack | Criteria against evidence, operations readiness, decision (G5) |
| Rollout plan | Rollout style, review taper, cutover, rollback trigger |
| Runbook | Owners, sampled checks, regression evals on every change, alerts |

Size is set by risk. **Full** if the agent can move money, touch personal data, act for customers or change an audited control: named approvers, risk and compliance at G2 and G5, full shadow mode. **Lite** otherwise. Gates are never skipped.

## Works with

- [Agentic Prompt](https://github.com/Gowrishankar4/agentic-prompt) — used for the Step 02 interview when installed.
- [Agentic Playbook](https://github.com/Gowrishankar4/agentic-playbook) — the agent folder can live inside a playbook.

Neither is required.

## Tested before release

Independent agents ran the quick check on three scenarios and the full journey on a fictional invoice-exception agent, through all 13 steps and 5 gates. Three rounds of testing found 39 issues, then 13, then 5 medium ones; all were fixed, and the final round found no blocking issues. The transcripts, the generated agent folder and the reports are in [`tests/`](tests/).

## Directory-safe by design

The plugin folder holds plain text and one icon: no scripts, hooks, servers, code blocks, links or install steps. `tools/check_directory_safe.py` (run in CI) keeps it that way so updates pass the Claude directory's automatic check. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Credit

The phases and steps are adapted from Anthropic's article [How Anthropic's engineers turn ideas into AI agents](https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents). This project is independent and not affiliated with or endorsed by Anthropic.

## License

MIT — see [LICENSE](LICENSE). Privacy: [PRIVACY.md](PRIVACY.md).
