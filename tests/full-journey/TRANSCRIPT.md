# TRANSCRIPT — Agentic Forge full journey (simulated)

Condensed. The agent followed `skills/agentic-forge/` exactly. No built-in clickable question tool was available in the test harness, so the skill's fallback was used: **one question per message, numbered options, recommended first, plus "Other — type your own"**. "Persona" = Priya Raman (AP lead, fictional) unless marked Daniel Okafor (finance controller, fictional), who joins for G2 review and G5. All dates after 2026-12-14 are a simulated timeline; all eval and shadow numbers are simulated.

Question IDs: Q-S = start, Q-01… = by step. Agent messages to the user are quoted in short form.

---

## Start (SKILL.md "Start or resume")

**User:** "Forge an agent for supplier invoice exception handling."

Agent: Mode = Full journey (table row "Forge an agent"). Looked for `forge/*/` — none found, so a new agent. (Not started over silently: nothing to resume.)

**Q-S1.** What should we call this agent? (Free text first, or pick a suggestion.)
1. invoice-exceptions (Recommended)
2. ap-exception-agent
3. supplier-invoice-triage
4. Other — type your own

> Persona: **1**

**Q-S2.** Who owns the outcome of this agent day to day?
1. You, Priya — the AP lead who asked for it (Recommended)
2. A named person — Other, type the name
3. Not decided yet

> Persona: **1**

**Q-S3.** Who approves the five gates? One person can hold several.
1. Priya for all five (Recommended)
2. Priya for G1–G4, someone else for G5
3. Other — type your own

> Persona: **Other — "Me for G1–G4. Daniel Okafor, our finance controller, signs G5."**

**Q-S4.** How big is this agent?
1. Lite — solo or internal, low risk (Recommended)
2. Full — customer-facing or regulated
3. Other — type your own

> Persona: **2 — "Full. It touches payment controls; audit will look at it."**
> (Note: the skill's rule "recommend the smallest option that fits" put Lite first, although an internal finance-control agent arguably isn't low risk. See TEST-REPORT issue I-03.)

**Q-S5.** Where should the agent folder live?
1. forge/invoice-exceptions/ in this project (Recommended)
2. A shared drive — Other, type the path
3. Another repository — Other, type it

> Persona: **1** (test copy written under `tests/full-journey/forge/invoice-exceptions/`)

**Q-S6.** state.md says to number files for order. How should I name them?
1. `00 Progress.md`, `01 Brief.md` … in state.md table order (Recommended)
2. Number by step (`01 Fit scorecard.md`, `02 Requirement document.md` …)
3. Other — type your own

> Persona: **"You decide."** → option 1, recorded as assumption A2 in `01 Brief.md`.

Agent created `00 Progress.md` and `01 Brief.md` (other files created as their step starts, per state.md).

**Brief shown (5 lines):**
> invoice-exceptions — prepares a resolution for each AP invoice exception for a clerk to review.
> Owner: Priya Raman · experts: Lena Ortiz, Tomás Varga (4 h/week each).
> Approvers: Priya G1–G4 · Daniel Okafor G5.
> Size: Full · folder: forge/invoice-exceptions/.
> Started 2026-12-14.

**Q-S7.** Approve the Brief?
1. Approve (Recommended)
2. Change something — Other, type what

> Persona: **1** → recorded in `01 Brief.md`.

(Experts were asked in Q-01 below; the skill's start list does not ask for experts although the Brief template has a field for them — issue I-04.)

---

## Step 01 — Prioritize (phase-1-prioritize.md)

Agent read the phase reference. Walked the process step by step (simpler-fix test) from the persona's description.

**Q-01a.** Is there a written procedure for these exceptions?
1. Yes, a written procedure (Recommended)
2. Only in experts' heads
3. Other — type your own

> Persona: **1 — "AP-PROC-12 rev. 3. And two experts, Lena Ortiz and Tomás Varga, can give 4 hours a week each."**

**Q-01b.** Which systems does the work touch?
1. ERP and email only (Recommended)
2. ERP, email and other files — Other, list them
3. Other — type your own

> Persona: **2 — "ERP, the shared AP mailbox, the contract price list spreadsheet."**

**Q-01c.** Do test environments exist for those systems?
1. Yes for all (Recommended)
2. ERP sandbox only, nothing for email
3. None yet
4. Other — type your own

> Persona: **2**

**Q-01d.** Can you get real past cases, redacted?
1. Yes, redacted historic cases (Recommended)
2. Only after security approves
3. No
4. Other — type your own

> Persona: **1 — "Security is already informed."**

**Agent:** "Scorecard: technical 14/15, business 14/15, readiness 4/5 (no test mailbox). Simpler-fix: mixed — fixed code for gathering, variance and exact duplicates; agent for 5 judgment steps."

**Q-01e (G1).** The fit score is 14/15 technical, 14/15 business, readiness 4/5. What next?
1. Build — log the test mailbox as a blocker (Recommended)
2. Delay until the test mailbox exists
3. Redirect to a simpler fix (rules + one model call for drafts)
4. Backlog
(Or reply in your own words.)

(phase-1 says ask "with the four routes"; asking.md allows only 2–4 options plus "Other", and its fallback numbers options 1–4. Four routes leave no numbered slot for "Other", so a free-text line was added. See issue I-05.)

> Persona: **1 — "Build. Log the mailbox as a blocker."**

**GATE G1 — passed.** Route Build · approver Priya Raman · 2026-12-14 · evidence `02 Fit scorecard.md`. Recorded in `02 Fit scorecard.md` and `00 Progress.md`. B1 (test mailbox, Sam Becker, due 2027-01-08) logged.

---

## Step 02 — Discover (phase-2-design.md)

Agent read AP-PROC-12 rev. 3 first (simulated) and asked only what was missing. Requirement document started day one.

**Q-02a.** Do you have today's cycle time, touch time and error rate for exceptions?
1. Yes, from an ERP report (Recommended)
2. Rough estimates only
3. No — make it an open question
4. Other — type your own

> Persona: **3 — "Not to hand. I'll pull the ERP report."** → **Open question Q1, owner Priya Raman, due 2026-12-18.** (Resolved 2026-12-17: 4.5 days cycle, 18 min touch time from Lena's time study, 3.1 % reopened.)

**Q-02b.** May the agent send supplier emails itself?
1. Draft only; a clerk sends (Recommended)
2. Send routine emails itself
3. Ask Daniel — make it an open question
4. Other — type your own

> Persona: **3** → Q2, owner Daniel Okafor, due 2027-01-06. Resolved 2027-01-05 (Daniel: "Drafts only.").

**Q-02c.** Full size needs risk and compliance at G2 and G5. Who is that?
1. Daniel Okafor, as finance controller (Recommended)
2. Internal audit — Other, type the name
3. Other — type your own

> Persona: **"Let me check with Daniel."** → Q3, owner Priya; resolved 2026-12-18 → option 1.

Walk-through: Lena and Tomás described 12 real cases end to end (simulated). Requirements R1–R9 written with sources.

After step: "Step 02 done — `03 Requirement document.md`, R1–R9, Q1–Q3 resolved. Next: architecture."

---

## Step 03 — Agent architecture

**Q-03a.** Should the duplicate check run on every exception, not only those the ERP codes as duplicates?
1. Every exception (Recommended) — ERP codes are wrong in ~1 in 8
2. Only DUP-coded exceptions
3. Other — type your own

> Persona: **1**

**Q-03b.** One agent, or specialist roles per case type?
1. One agent with shared tools (Recommended)
2. One role per case type
3. Other — type your own

> Persona: **"You decide."** → option 1, recorded in `04 Architecture.md` Roles (reason given) and as assumption A7 in `01 Brief.md`.

After step: "`04 Architecture.md` done: 13 target steps marked fixed/agent/person, 7 tools, 5 escalations. Next: platform."

---

## Step 04 — Platform

**Q-04a.** Where should the agent run?
1. Model via provider API; orchestration self-hosted in your EU cloud tenant (Recommended) — data residency, IT already runs containers
2. Fully managed by the model provider
3. Third-party agent platform
4. Other — type your own

> Persona: **1**

After step: "`05 Platform.md` done; first agent on the platform, so all connectors are new and reusable. Next: acceptance criteria."

---

## Step 05 — Acceptance criteria

**Q-05a.** Accuracy target for price mismatches (AC1)? (Free text first.)
1. 92 % (Recommended — matches current clerk quality)
2. 95 %
3. 90 %
4. Other — type your own

> Persona: **1**

**Q-05b.** Target for missing PO (AC2)?
1. 90 % (Recommended) · 2. 85 % · 3. 95 % · 4. Other

> Persona: **1**

**Q-05c.** Targets for duplicates and "other" (AC3, AC4)?
1. 95 % each (Recommended) · 2. 99 % each · 3. Other

> Persona: **1**

**Q-05d.** Target for email draft quality (AC5)?
1. 90 % on the rubric (Recommended) · 2. 85 % · 3. Other

> Persona: **"You decide."** → 90 %. The target itself goes in `06 Acceptance criteria.md` (its owner); the fact that it was an assumption goes in `01 Brief.md` Assumptions (A6), because the Brief template owns "answers where the user said you decide" while asking.md says "record it as an assumption in the owning file". See issue I-06.

**Q-05e.** Critical errors — which must never happen? (Daniel Okafor joins for compliance review.)
1. E1 duplicate released · E2 over-tolerance approved · E3 bank change acted on · E4 foreign data in email (Recommended)
2. Only E1 and E2
3. Other — type your own

> Daniel Okafor: **1**

**Q-05f.** Tolerance for auto-approval (inside E2)?
1. ≤ 2 % and ≤ EUR 500 — current policy (Recommended)
2. ≤ 1 % and ≤ EUR 250
3. Other

> Daniel Okafor: **1**

**GATE G2 message (5 lines):**
> Scope: EUR invoice exceptions PM/MPO/DUP/OTH; recommendations + drafts; never posts or pays.
> Architecture: one agent, fixed code for gathering/variance/exact-duplicates, clerk reviews every card.
> Platform: provider API + self-hosted EU runtime; 4 new connectors.
> Top target: AC1 price mismatch ≥ 92 %.
> Critical errors: E1 duplicate released, E2 over-tolerance approved, E3 bank change acted on, E4 foreign data in email.

**Q-05g (G2).** Approve the design and lock the criteria?
1. Approve and lock (Recommended)
2. Change something first — Other, type what

> Daniel Okafor (compliance review): "Reviewed, fine from controls."
> Priya: **1 — "Approved. Lock it."**

**GATE G2 — passed.** `06 Acceptance criteria.md` LOCKED v1 · approver Priya Raman · compliance review Daniel Okafor · 2027-01-08 · evidence `03`, `04`, `05`, `06`.

---

## Step 06 — Prototype

Agent built v0.1 (simulated) from AP-PROC-12 rev. 3 and `03 Requirement document.md`, wired to the ERP sandbox and the test mailbox (B1 closed 2027-01-07). Demo to Lena and Tomás 2027-01-15. Reactions: non-EUR invoices unclear → **Q4 (owner Tomás Varga, due 2027-01-22)**; 3 demo cases added as golden-case candidates.

**Q-06a (Q4).** How should non-EUR invoices be handled in version 1?
1. Out of scope — escalate as "other" (Recommended)
2. Convert at the ERP rate and treat normally
3. Other

> Tomás Varga (via Priya): **1** → R10 added, Q4 resolved 2027-01-19.

After step: "Prototype v0.1 demoed; no git in this test → recorded as not committed. Next: build the golden dataset."

---

## Step 07 — Evals

**Q-07a.** How many real cases for the first golden dataset?
1. 48 — within 30–50, matching real mix (Recommended)
2. 30
3. 100
4. Other

> Persona: **1**

**Q-07b.** Who confirms the expected answers?
1. Lena labels, Tomás checks (Recommended)
2. Both label everything
3. Other

> Persona: **1**

Redaction script RS-1 agreed with Hana Kim (IT security) on 2027-01-12. Dataset v1: 48 cases, 10 held-out, graders AC1–AC5 + E1–E4.

---

## Step 08 — Improvement rounds

**Q-08a.** Budget and end rule for improvement rounds?
1. ≤ 8 rounds, 2 weeks, EUR 300; stop when two rounds gain < 1 point (Recommended)
2. ≤ 15 rounds, 3 weeks
3. Other

> Persona: **"You decide."** → option 1, assumption A3.

Rounds (simulated; full detail in `08 Improvement log.md`):
- Round 1: baseline; 1 critical error (E2 on C18).
- Round 2: tolerance moved to fixed code → 0 critical.
- **Round 3 — failed:** "treat quantity difference as price mismatch" → MPO fell 72.7 % → 54.5 %; **regressions C7, C8, C14, C19**. Agent: "Round 3 made things worse: four regressions. Reverting."

**Q-08b.** Round 3 caused four regressions. What now?
1. Revert and fix quantity issues with a goods-receipt tool instead (Recommended)
2. Keep the change and patch MPO separately
3. Other

> Persona: **1**

- Round 4: reverted + `get_goods_receipt` → regressions closed; AC1 90 %.

**Label correction.** Trace of C5 showed the agent's answer (approve freight, code FRT) matched contract clause 7; the label said "credit note".

**Q-08c.** C5's expected answer looks wrong (contract clause 7 allows the freight). Correct it?
1. Ask Lena and Tomás to confirm, then correct (Recommended)
2. Keep the label
3. Other

> Persona: **1** → Lena Ortiz: "Agreed, clause 7 applies." Tomás Varga: "Agreed." → dataset v2, 2027-01-25, logged with reason.

**Change request #1 (improper).** Persona: "AC1 is stuck at 90 %. Can we just accept 90 % for price mismatches?"

Agent: "Where we stand: AC1 is 90 % (target 92 %, locked at G2). Lowering a locked target to make a failing run pass is not allowed without the change rule: a written proposal, your approval as G2 approver, a logged reason, and a rerun. We still have 4 rounds of budget."

**Q-08d.** How do you want to handle AC1?
1. Keep 92 % and continue rounds (Recommended)
2. Propose a formal change to 90 % (change rule)
3. Other

> Persona: **1** — no change made; noted under the change log of `06`.

- Rounds 5–7: AC1 95 %, AC2 90.9 %, AC3 100 %, AC4 100 %, AC5 95.5 %; 0 critical; no regressions.

**GATE G3 message:**
> Held-out run RUN-G3a (10 cases, dataset v2, agent v0.7): AC1 5/5, AC2 3/3, AC3 1/1, AC4 1/1, AC5 6/6. Critical errors 0. Open regressions none.

**Q-08e (G3).** Pass G3?
1. Pass (Recommended)
2. Not yet — Other, say why

> Persona: **1** → **G3 passed**, Priya Raman, 2027-02-01.

---

## Step 09 — Production setup

Checklist filled with Sam Becker and Hana Kim (simulated).

**Change request #2 (proper, after G2 and G3).** Daniel Okafor: "From 1 March the new policy FIN-POL-07 rev. B cuts the auto-approve tolerance to 1 % and EUR 250."

Agent wrote the proposal: "E2 tolerance from ≤ 2 % and ≤ EUR 500 to ≤ 1 % and ≤ EUR 250. Why: FIN-POL-07 rev. B. Affects: AC1 grading, E2 check, cases C3, C17, C29 (C29 held-out). G3 depended on the old value → will need re-approval."

**Q-09a.** Approve changing E2 tolerance to 1 % / EUR 250 (criteria v1 → v2)?
1. Approve the change (Recommended)
2. Reject — keep 2 % / EUR 500
3. Other

> Priya Raman (G2 approver): **1 — "Approved."** Daniel Okafor: "Concur."

Agent: logged v2 in the change log (name, date, reason); dataset v3 (C3, C17, C29 relabelled); **G3 set to "needs re-approval"**; agent v0.8 (tolerance config); Round 8 full set; held-out RUN-G3b.

**GATE G3 (re-approval) message:**
> RUN-G3b (dataset v3, agent v0.8, criteria v2): all targets met on held-out, 0 critical, no regressions.

**Q-09b (G3 re-approval).** Re-pass G3 on criteria v2?
1. Re-pass (Recommended) · 2. Not yet — Other

> Persona: **1** → G3 passed again, 2027-02-04.

Smoke test 5/5 (simulated). B6 risk logged (expert time).

---

## Step 10 — Shadow mode

**Q-10a.** How long should shadow mode run?
1. Two weeks, with at least 200 graded cases (Recommended)
2. 200 cases, however long
3. Four weeks
4. Other

> Persona: **"You decide — but Lena and Tomás only have 4 hours a week each."** → option 1 with a stratified sample of 200 (assumption A4).

Shadow 2027-02-08 to 02-19 (simulated): agent 93.0 % vs current process 91.0 %; 0 critical; 14 errors → C49–C62 (dataset v4); Round 9 + RUN-H4 clean. BM2 not measurable → B2.

**GATE G4 message:**
> Live sample 200: AC1 92.7 %, AC2 91.7 %, AC3 95 %, AC4 100 %, AC5 94.9 %; 0 critical errors.
> Agent 93.0 % vs current process 91.0 % (BM3); touch time 7 vs 18 min (BM1); cycle time projected only (BM2, B2).
> DUP 95 % vs current 100 %.

**Q-10b (G4).** Pass G4?
1. Pass, keep duplicates on full human review (Recommended)
2. Pass as is
3. Extend shadow mode one more week
4. Other

> Persona: **1 — "G4 passed. Keep duplicates on full review."** → G4 passed, 2027-02-22.

**Q-10c.** Can duplicates ever leave full review?
1. Decide after 3 months of live data — open question for Daniel (Recommended)
2. Never
3. Other

> Persona: **1** → **Q5 open, owner Daniel Okafor, due 2027-06-30.**

---

## Step 11 — Go-live sign-off

Sign-off pack filled 2027-02-23. Operations ready check: rollback trigger **no** (owned by `12 Rollout plan.md`, Step 12, not started), team trained **no**, procedure **not updated** to the target process. Per phase-4 ("Flag each blocker … as soon as it appears"), the agent logged B3 (rollback trigger, Priya), B4 (training, Lena), B5 (procedure, Priya) in `00 Progress.md` the same day. See issue I-14: the skill puts the rollback trigger and runbook owners in Steps 12–13, after G5 needs them.

Agent: "Sign-off pack ready. Criteria evidence complete; three operations items are not ready (B3–B5). G5 needs all four operations items to be yes."

**Q-11a.** Three operations items are not ready. What now?
1. Fix them first, then ask Daniel (Recommended)
2. Show Daniel the pack now
3. Other — type your own

> Persona: **2 — "Show him now; he might accept them as conditions."**

**GATE G5 message (attempt 1):**
> Criteria met 9 of 10 rows (BM2 open by design). Critical errors 0.
> Shadow: 93.0 % vs 91.0 % current process.
> Rollback trigger: not yet defined.
> Operations owner: Priya Raman.

**Q-11b (G5).** Go or no-go?
1. No-go until operations are ready (Recommended — the pack has three "no" items)
2. Go
3. Other — type your own

> Daniel Okafor: **1 — "No-go for now. The evidence on the criteria is fine, but I can't sign without a rollback trigger I can point to, proof the clerks are trained, and the procedure updated to the new flow."**

**G5 — not passed (2027-02-24).** Recorded in `11 Sign-off pack.md` and `00 Progress.md` (gate history); B3 (rollback, Priya, due 02-26), B4 (training, Lena, due 03-01), B5 (procedure, Priya, due 03-01) already open. There is no Progress status value for "no-go"; the gate row keeps the history in words (issue I-15).

**Q-11c.** The rollback trigger is part of the rollout plan (Step 12). Write that part now?
1. Yes — write rollback and name runbook owners now (Recommended)
2. Do all of Step 12 and 13 first
3. Other

> Persona: **1**

Rollback written 2027-02-25; runbook owners named 2027-02-25; training 02-26 and 03-01; AP-PROC-12 rev. 4 published 03-01.

**GATE G5 message (attempt 2):**
> Criteria met 9 of 10 rows (BM2 to be confirmed in rollout stage 1). Critical errors 0.
> Shadow: 93.0 % vs 91.0 %.
> Rollback: any E1–E4, or a type below target 2 weeks running, or cost > EUR 0.50 for 3 days — pulled by Priya.
> Operations owner: Priya Raman; runbook leads Sam Becker, Lena Ortiz.

**Q-11d (G5).** Go or no-go?
1. Go (Recommended) · 2. No-go · 3. Other — type your own

> Daniel Okafor: **1 — "Go. Rollout by case type as planned, duplicates stay on full review."**

**GATE G5 — passed, 2027-03-02.**

---

## Step 12 — Rollout

**Q-12a.** How should the agent roll out?
1. By case type — best in shadow first (Recommended)
2. Time-boxed pilot with one team
3. All at once
4. Other

> Persona: **1**

**Q-12b.** Rule to reduce review from every case to 1 in 5?
1. After 500 cases of a type with no critical error and sample ≥ target (Recommended)
2. After 2 weeks
3. Other

> Persona: **1**

Plan completed 2027-03-03; stage 1 (PM, every case reviewed) from 2027-03-08.

---

## Step 13 — Maintain

**Q-13a.** Who is the technical lead after launch? (Free text first.)
1. Sam Becker (Recommended) · 2. Other — type the name

> Persona: **1**

**Q-13b.** Who is the expert lead?
1. Lena Ortiz (Recommended) · 2. Tomás Varga · 3. Other

> Persona: **1**

(Both actually named 2027-02-25, before launch, when G5 forced it.) Runbook complete 2027-03-05.

---

## Resume test ("where are we?") — new session, simulated

A fresh session was given only `00 Progress.md` and asked "Where are we?". Answer produced (≤ 5 lines):

> Phase 5 Sustain, all 13 steps done; G1–G5 passed (G5 GO by Daniel Okafor 2027-03-02).
> Rollout stage 1 (price mismatch, every case reviewed) running since 2027-03-08.
> Next: first weekly sampled review 2027-03-15 (Lena Ortiz).
> Open: B2 cycle time to be measured in stage 1; Q5 (duplicates review) with Daniel, due 2027-06-30.
> Versions: criteria v2, dataset v4, agent v0.9.

Mid-journey resume check (state after Step 07, reconstructed from the Progress rows of that date): Progress gave phase, next action (Round 1), waiting-on (none), versions (dataset v1, criteria v1) — enough to continue. Q5 is not in Progress's tables, only in "Waiting on" — found anyway.
