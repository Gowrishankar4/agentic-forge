# Phase 2 — Discover and design (Steps 02–05)

Goal: understand the work as it is today, design the agent and its platform, and lock what "good" means before building. Ends at gate G2.

## Step 02 — Discover

Start the Requirement document (`templates/requirement-document.md`) on day one and fill it as you learn.

1. **Interview.** Click-to-answer questions with the business owner and experts. Read any written procedure first and ask only what is missing. If the Agentic Prompt skill is available, run it in handoff mode and place its approved spec here.
2. **Walk the work end to end.** Ask the experts to describe real cases from start to finish: inputs, systems touched, decisions, hand-offs, exceptions.
3. **Record the baseline.** Volume (cases per week), cycle time, error rate and quality as they are today, with where each number came from. Missing numbers become open questions with an owner.

The Requirement document covers: business problem, current state, proposed scope and out of scope, guardrails, evals plan, security, roles, timeline, assumptions and open questions.

## Step 03 — Design the agent architecture

Fill `templates/architecture.md`.

1. **Rethink the process first.** Do not wrap the old process in an agent; ask what the ideal end-to-end flow would be.
2. **Write the target state at the same detail as the current state**, step by step, so nothing gets dropped.
3. Define: triggers (what starts a run), tools (each built around a task, not a raw system), decision points, escalation paths (when the agent hands to a person, and to whom), and roles (if the work splits into specialist parts, describe each role's job and inputs).
4. Mark which steps stay fixed code and which need the agent's judgment.

## Step 04 — Design the platform

Fill `templates/platform.md`.

- **Connectors:** usually one per source system, with tools shaped around the tasks the agent performs.
- **Runtime:** an isolated, sandboxed place where the agent runs, with logs and limits.
- **Hosting:** managed by the model provider, by a third party, or self-hosted — decided by data rules and the team's capacity to operate it.
- **Shared, not per agent:** one platform per company or business unit, reused by every agent. Note what already exists and what this agent adds.

## Step 05 — Design the acceptance criteria

Fill `templates/acceptance-criteria.md` with the business owner, the experts and risk or compliance. Agree in writing:

- **Accuracy targets** per case type.
- **Critical errors:** the mistakes that must never happen, agreed with risk and compliance, each with a cost weight.
- **Human checkpoints:** where a person must review or approve.
- **Access rights:** what the agent may read, write and trigger, and as whom.
- **Interaction design:** how people start, watch and correct the agent.
- **Business metrics:** the baseline numbers the agent must beat, and by how much.

## Gate G2 — design approved, criteria locked

Show a five-line summary: scope, architecture in one line, platform in one line, the top accuracy target, the critical errors. Ask the approver to approve. On approval, mark the Acceptance criteria file **LOCKED** with the approver and date. From here on, any change follows the change rule in `references/gates.md`.
