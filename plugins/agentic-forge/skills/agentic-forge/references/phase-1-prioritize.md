# Phase 1 — Prioritize (Step 01)

Goal: decide whether this idea should become an agent now. Output: the Fit scorecard (`templates/fit-scorecard.md`) and a route. Ends at gate G1.

If the user brings a list of ideas, score each one quickly and rank them; take the top one into the full journey.

## Checkpoint A — Is it agent-shaped?

### First, the simpler-fix test

Walk the process step by step. For each step, ask whether a simpler fix does it well:

- plain code or a rules engine (fixed, repeatable logic),
- a single model call (one input, one output, no tools),
- an existing product or feature the team already has,
- a classic machine learning model or a solver (scoring, ranking, scheduling).

Mark each step "fixed" or "judgment". An agent fits only where several judgment steps need tools, decisions and steering. If every step is fixed or one call does it, the verdict is **Redirect** to the simpler fix.

### Then score technical fit (1 = poor, 3 = strong)

| Check | Question |
|---|---|
| Orchestration | Does the work need several steps and tools in an order that depends on the case? |
| Judgment | Does it need reading, weighing and deciding that rules cannot capture? |
| Steerability | Can experts describe how a good worker does it, in words? |
| Verifiable output | Can a person or a test tell a good result from a bad one? |
| Definability | Are the start, the end and the boundaries of the task clear? |

### And business fit (1 = poor, 3 = strong)

| Check | Question |
|---|---|
| Value | Is the time, money or quality gain worth the effort? |
| Volume | Does the task happen often enough to matter? |
| Error tolerance | Is the cost of a wrong result bearable, or can it be caught? |
| Compensating controls | Are there reviews, limits or checks that catch mistakes? |
| Durability | Will this process still exist in a year? |

## Checkpoint B — Is it ready to build?

Score each 0 (missing) or 1 (in place):

| Check | Question |
|---|---|
| Systems | Do we know which systems the agent must read or write, and do test environments exist? |
| Process knowledge | Is there a written procedure, or experts who can explain it? |
| Data access | Can the team get real, redacted cases and access to the systems? |
| People | Is there a named business owner, and experts with time set aside? |
| Security and compliance | Has security or compliance been told, and is there an early view? |

## Verdict and route

Show the scorecard (technical out of 15, business out of 15, readiness out of 5, and the simpler-fix result) and recommend one route:

- **Build** — agent-shaped, strong fit, readiness 4–5 → go to Phase 2.
- **Delay** — agent-shaped but readiness 3 or less → list what is missing, with an owner for each.
- **Redirect** — a simpler fix does it → name the simpler fix.
- **Backlog** — weak value or durability → park it with the reason.

These thresholds are a starting point; the approver decides. Ask one clickable question with the four routes, the recommended one first.

## Quick check mode

For "is this agent-shaped?": ask at most three clickable questions to understand the process, fill the scorecard from the answers, give the verdict with the two or three reasons that decided it, and offer to start the full journey if the verdict is Build. Save the scorecard only if the user wants to continue.

## Gate G1

Record the route, the approver and the date in the Fit scorecard and the Progress file (`references/gates.md`).
