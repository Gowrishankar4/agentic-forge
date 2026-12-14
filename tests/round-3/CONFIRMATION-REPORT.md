# Round 3 — Confirmation report, Agentic Forge

- **Skill under test:** `plugins/agentic-forge/skills/agentic-forge/` (SKILL.md, references ×9, templates ×15), plugin.json v1.0.0. No skill file was edited.
- **Baseline:** `tests/round-2/REGRESSION-REPORT.md`, which left Q1, I-06, I-07 and I-13 partly resolved and raised N-01 to N-13. `tests/FIXES.md` ("Fixes after round 2") was read, but every claim below was checked against the current text, not against FIXES.md.
- **Method:** a full read of every skill file; greps across the repo for old terms ("three questions", "1–5", "seven", "smallest", "customer-facing", "twice more", "never alone", old file numbers); the three quick-check scenarios re-run with the round-1 personas (`tests/quick-check/scenario-*.md`), following only the current Phase 1 and asking rules. No question tool is assumed, so questions use the numbered fallback (`r/asking` L19), as in rounds 1 and 2. `tools/check_directory_safe.py` was also run and passes.
- **Path shorthand:** `S` = SKILL.md, `r/` = references/, `t/` = templates/. Line numbers are those of the current files.

---

## 1. Status of the open items

Totals: **RESOLVED 15 · PARTLY 1 (N-06) · NOT RESOLVED 0**. N-13 is noted only, because it concerns files outside the plugin.

| # | Status | Evidence (current text) | Remaining note |
|---|---|---|---|
| Q1 | **RESOLVED** | `r/phase-1` L67: "readiness 3 or 3.5, **and** People and Process knowledge both score 1 → **Build**. The missing parts … log each as a blocker (B) with an owner, due before Step 06". | Security at 0.5 or 1 no longer changes the route: Scenario 2 gives Build at 3.5 and at 4.0, and also at 3.0 if Systems drops to "?" (see re-run 2). |
| I-06 | **RESOLVED** | `t/requirement-document`: there is no "Assumptions" section left. `r/phase-2` L13: "People's names and assumptions live in the Brief." `t/brief` L15–21 has the Assumptions table. `r/asking` L14: "record it as an assumption with an ID in the Brief (A1, A2 …)". | — |
| I-07 | **RESOLVED** | `t/requirement-document` L37–44: "Names and time set aside live in 00 Brief. Here, what each role does for this agent: \| Role \| Responsibilities in this agent \|". There is no Person column. | Minor: `r/state` L14 (02) and L15 (03) both list "roles" as owned. They mean different things (human roles and the agent's specialist roles), but the same word is used for both. See L-4. |
| I-13 | **RESOLVED** | `r/gates` L33: "If the G2 approver is the one who asked for the change, a second person also approves … In Lite, when one person holds every role, they may approve alone; record that it was a self-approval." L36–40 list the gates each change reopens: "a target (AC), error type or weight (E), or grader → G3 and G4; an access right (AR) → Step 09 is rechecked, then G4; a human checkpoint (HC) or business metric (BM) → G4 … After G5, follow the runbook's change process instead." | Edge cases are listed under L-5. |
| N-01 | **RESOLVED** | `r/phase-1` L65–68, rule 4, second bullet (quoted under Q1). | The new bullet creates a side effect: it lets Build go ahead with Security at 0 or 0.5 while promising that every gap can wait "until Step 06". See M-2. |
| N-02 | **RESOLVED** | `r/phase-1` L87–88: Q3 and Q4 have four tick items each plus "Other". `r/asking` L20: "Every question, including tick-all questions, has at most four options plus 'Other'. If more items are needed, split them into two questions by topic." The `r/asking` L31–32 example is the same list as Q3. A grep finds no "1–5" cap left. | — |
| N-03 | **RESOLVED** | `r/phase-1` L83–88 give canonical option sets for all four questions. Q1 is "(one answer)", Q2–Q4 are "(tick all that apply)". | The mapping from options to scores is not written down. See M-3. |
| N-04 | **RESOLVED** | Same text as I-13 (`r/gates` L33, L36–40). | — |
| N-05 | **RESOLVED** | `r/phase-1` L97: "To save a quick check (any route), ask for a working name, then create the agent folder with 00 Progress (G1 row status "advisory: ROUTE", next step and gaps as blockers) and 01 Fit scorecard. The Brief is added if the journey starts later." | This is an exception to "create only 00 Progress and 00 Brief" (`r/state` L7, `S` L41) that only phase-1 states. "advisory: ROUTE" is not one of the listed status values. See L-2. |
| N-06 | **PARTLY** | Fixed in `r/evals` L55: "Before G4, run the held-out set once more on the release version. It must meet the same conditions as G3 … if it does not, G4 is not passed". The attempt limit is consistent: `r/evals` L51 "at most three gate attempts (G3 or the run before G4) that fail" and `t/improvement-log` L14 "at most three failed gate attempts, then it is refreshed". | Still open: the two places that state G4's pass condition leave out the pre-G4 held-out run. `r/gates` L10: "G4 … Passes when: The graded shadow sample meets the criteria, and the business metrics measurable in shadow match or beat the current process". `r/phase-3` L44 says "run the held-out set once on the release version" with no condition, and L48 ("G4 passes when …") does not mention it. See M-1. |
| N-07 | **RESOLVED** | `r/phase-1` L85: "If the answer is 'Same steps every time', stop here: the route is Redirect (rule 1); mark the other checks 'not scored'." | `t/fit-scorecard` has no "not scored" marker, and step 3 still asks for "the three totals". See L-3. |
| N-08 | **RESOLVED** | `t/runbook` L5: "**Operations owner:** (the technical lead unless named here)". `r/phase-4` L17: "a named operations owner (the runbook's technical lead unless the runbook names someone else)". `t/signoff-pack` L22 points to 13 Runbook. | — |
| N-09 | **RESOLVED** | `r/evals` L24: "The approver may pass G3 on an indicative result only with the reason recorded; otherwise add held-out cases first." | — |
| N-10 | **RESOLVED** | `r/phase-1` L103: "When the gaps behind a Delay close, re-score readiness and record a new G1 row; the earlier row stays." `t/progress` L23: "Earlier attempts stay in the table as their own rows." | — |
| N-11 | **RESOLVED** | `r/phase-1` L58: "Score the parts you know; a check nobody was asked about is marked '(inferred)' with the reason. Use '?' only when nothing about the check is known". | — |
| N-12 | **RESOLVED** | Same text as I-06 and I-07. | — |
| N-13 | *Noted (outside the plugin)* | `tests/README.md` L14: "Round-1 files show the skill as it was before the fixes (for example, older file names in the generated agent folder)." The files themselves still use the old names (`01 Brief.md`, `02 Fit scorecard.md`). | Labelled, so acceptable. The root README is a separate problem; see M-4. |

---

## 2. Quick-check re-runs (current rules)

Format: no question tool, so the `r/asking` L19 fallback: one question per message, numbered options, then "Other — type your own". All four quick-check questions are fact questions, so none is marked "(Recommended)" (`r/asking` L11). Where the opening message already answers a question, the matching option is moved first and marked "(from what you said)". Next-step questions are decisions, so they do carry "(Recommended)". Scores that were not asked directly are marked *(inf)*. Persona answers follow the round-1 persona descriptions.

### Scenario 1 — Nightly POS sales summary (expected Redirect)

Opening: *"Is this agent-shaped? Every night we copy yesterday's sales totals from our POS export into a Google Sheet and email the store managers a summary."*

| # | Question and options as shown | Persona answer |
|---|---|---|
| Q1 The work | "How does the work vary from case to case?" 1 Same steps every time (from what you said) · 2 Mostly the same, a few judgment calls · 3 Varies: reading, deciding and several tools in a changing order · Other — type your own | **1**: "Same columns for years; same table every night." |
| — | **Early exit** (`r/phase-1` L85). Q2–Q4 are not asked. | — |

Scores: simpler-fix test gives **simpler fix**, because every step is fixed (export, append, compare, templated email). Orchestration 1 and Judgment 1 come from Q1. Every other check is marked "not scored". Size Lite *(inf)*. Sensitive data: no *(inf)*.

Route: **Redirect, by rule 1** ("Simpler-fix result is 'simpler fix' → Redirect"). Rule 2 would also fire. The chat shows the simpler-fix result, the route and three reasons. Totals are shown as "not scored" (see L-3).

Next step (`r/phase-1` L95): "1 Outline the simpler fix (Recommended) · 2 Save this check · 3 No thanks · Other — type your own". Persona: 1.

**PASS.** One question plus the next-step question. N-07 is confirmed fixed.

### Scenario 2 — AP invoice exceptions (expected Build)

Opening: *"Should this be an agent? … about 400 supplier invoice exceptions a week — price mismatches, missing purchase orders, duplicate invoices. Someone checks the ERP, emails the supplier or buyer, and decides to approve, hold or reject."*

| # | Question and options as shown | Persona answer |
|---|---|---|
| Q1 The work | 1 Varies: reading, deciding and several tools in a changing order (from what you said) · 2 Mostly the same, a few judgment calls · 3 Same steps every time · Other | **1**: "The ERP auto-approves small tolerances and blocks exact duplicates. The rest needs PO and receipt history, chasing people and reading their replies." |
| Q2 The value (tick all) | 1 Happens daily or more (from what you said, ~400 a week) · 2 A wrong result is costly · 3 Mistakes are caught by a later check · 4 The process will still exist in a year · Other | **"1, 2, 3, 4"**: "A wrong approval is an overpayment, but the payment approval run catches it." |
| Q3 People and knowledge (tick all) | 1 Written procedure · 2 Experts with time set aside · 3 A named business owner · 4 Security or compliance has given an early view · Other (for example "security informed, no view yet") | **"1, 2, 3"** plus Other: "Security knows and asked us to bring them the design." |
| Q4 Systems and data (tick all) | 1 We know which systems it must use · 2 A test environment exists · 3 Real cases can be redacted and shared · 4 Test access to the systems · Other | **"1, 3"** plus Other: "No idea about an ERP test environment; IT would know. ERP access for the agent not requested." |

Scores:

| Area | Checks | Total |
|---|---|---|
| Simpler-fix | **mixed**: tolerances and exact duplicates stay as ERP rules; fit is scored on the judgment steps only | — |
| Technical | Orchestration 3 (Q1) · Judgment 3 (Q1) · Steerability 3 *(inf: written procedure)* · Verifiable 3 *(inf: cases with recorded decisions)* · Definability 3 *(inf: three named exception types)* | **15/15** |
| Business | Value 3 *(inf: ~400 a week)* · Volume 3 (Q2) · Error tolerance 2 (Q2: costly but caught) · Controls 3 (Q2) · Durability 3 (Q2) | **14/15** |
| Readiness | Systems 0.5 (known; test environment not known, parts-you-know rule L58) · Process 1 (Q3) · Data 0.5 (cases yes, test access no) · People 1 (Q3) · Security 0.5 (Other: "informed, no view yet") | **3.5/5** |

Size: Full (moves money; audited control). Sensitive data: yes (supplier contact and bank details).

Route: rules 1–3 do not fire. Rule 4 applies (15 ≥ 11, 14 ≥ 10). Readiness 3.5 is below 4, but it is 3 or 3.5 with People = 1 and Process = 1, so the result is **Build, by rule 4 (second bullet)**. Blockers due before Step 06: B1 "Confirm ERP test environment" (AP lead with IT) and B2 "Request agent test access to the ERP" (AP lead). The security gap is listed too (see M-2).

The route is stable: Security 1 gives 4.0 (Build, first bullet), and Systems "?" gives 3.0 (still Build). It changes only if People or Process drops below 1.

Next step (`r/phase-1` L92): "1 Start the full journey (Recommended) · 2 Save this check for later · 3 Not now · Other". Persona: 1.

**PASS.** Four questions plus the next-step question. N-01 and Q1 are confirmed fixed: the round-2 failure (Delay at 3.5) is gone.

### Scenario 3 — Hospital billing inbox triage (expected Delay)

Opening: *"Is a support-triage agent a good idea for our hospital's patient billing inbox? ~1,500 emails a month."*

| # | Question and options as shown | Persona answer |
|---|---|---|
| Q1 The work | 1 Same steps every time · 2 Mostly the same, a few judgment calls · 3 Varies: reading, deciding and several tools in a changing order · Other. The opening does not answer it, so no option is marked "(from what you said)". | **2**: "Staff find the patient in the billing system, check the balance and claim status, then answer simple things or route to insurance, financial assistance or refunds; complaints come to me." |
| Q2 The value (tick all) | 1 Happens daily or more (from what you said, ~1,500 a month) · 2 A wrong result is costly · 3 Mistakes are caught by a later check · 4 The process will still exist in a year · Other | **"1, 2, 4"**: "Nothing reviews replies. The backlog is our biggest complaint driver." |
| Q3 People and knowledge (tick all) | (same four as Scenario 2) | **"3"** plus Other: "Nothing written; two senior reps know it but have no time. Compliance not contacted." |
| Q4 Systems and data (tick all) | (same four as Scenario 2) | **"1"**: "We know the billing system and the shared inbox. Patient data; nothing approved." |

Scores:

| Area | Checks | Total |
|---|---|---|
| Simpler-fix | **mixed**: routing alone would be one model call; look-up-then-answer-or-route needs an agent | — |
| Technical | Orchestration 2 (Q1 plus typed detail) · Judgment 2 (Q1) · Steerability 3 *(inf: experts can say it in words)* · Verifiable 3 *(inf)* · Definability 2 *(inf: answer-versus-route line not defined)* | **12/15** |
| Business | Value 3 *(inf: "biggest complaint driver")* · Volume 3 (Q2) · Error tolerance 1 (Q2) · Controls 1 (Q2, not ticked) · Durability 3 (Q2) | **11/15** |
| Readiness | Systems 0.5 · Process 0.5 (experts can explain, nothing written) · Data 0 · People 0.5 (owner, no expert time) · Security 0 (not informed) | **1.5/5** |

Size: Full (personal data; acts for customers). Sensitive data: yes (patient data).

Route: rule 2 does not fire (Orchestration 2, Judgment 2), and rule 3 does not fire (Value 3, Durability 3). Rule 4 applies (12 ≥ 11, 11 ≥ 10). Readiness 1.5 is not 4 or more and not 3–3.5, so the result is **Delay, by rule 4 (third bullet)**. Gaps are listed with roles as owners.

How sensitive the result is to scoring: technical stays at 11 or more even if Steerability is 2, and business has one point of headroom. Two readings could change the route; neither is settled by the text (see M-3):

- Q1 option 2 ("Mostly the same, a few judgment calls") read as Orchestration 1 would give **Redirect by rule 2**.
- An unticked "will still exist in a year" read as Durability 1 would give **Backlog by rule 3**.

Next step (`r/phase-1` L93): "1 Save the gaps with owners (Recommended) · 2 Outline an interim routing-only model call · 3 Not now · Other". Persona: 1. The agent then asks for a working name (2–3 suggestions) and creates 00 Progress (G1 "advisory: Delay", gaps as B rows) and 01 Fit scorecard (`r/phase-1` L97).

**PASS.** Four questions, the next-step question, then the working-name question.

| Scenario | Expected | Actual | Deciding rule | Questions | Result |
|---|---|---|---|---|---|
| 1 POS summary | Redirect | Redirect | 1 (after early exit at Q1) | 1 + next step | **PASS** |
| 2 AP exceptions | Build | Build | 4, second bullet (readiness 3.5, People 1, Process 1) | 4 + next step | **PASS** |
| 3 Billing triage | Delay | Delay | 4, third bullet (readiness 1.5) | 4 + next step | **PASS** |

All option sets fit the limits: Q1 has three options plus Other, and Q2–Q4 have four plus Other each.

---

## 3. Cross-file consistency pass

| Topic | Files checked | Result |
|---|---|---|
| Question count | `S` L31 "up to four questions"; `r/phase-1` L83 "up to four questions". A grep finds no "three questions" left in the plugin. | Consistent. |
| Option limits | `S` L25 "2–4 options … plus 'Other'"; `r/asking` L8, L19 ("numbered 1–4"), L20 ("at most four options plus 'Other'"); quick-check sets have 3 or 4 options; route question has 4; `r/asking` L35 example has 4. | Consistent. Option label length is out of line; see L-1. |
| "(Recommended)" on fact questions | `S` L25 vs `r/asking` L10–11. | **Contradiction.** See M-5. |
| Gate reopen rules | `r/gates` L36–40; `t/acceptance-criteria` L41 "Gates to pass again"; `t/progress` L23 "needs re-approval"; `S` L35; `r/phase-2` L46; `r/state` L50. | Consistent. Edge cases under L-5. |
| G4 pass condition | `r/gates` L10, `r/phase-3` L44/L48 vs `r/evals` L55. | Incomplete in two of the three places. See M-1. |
| Held-out attempt limit | `r/evals` L51, `t/improvement-log` L14, `r/phase-3` L30, `r/gates` L47. | Consistent: three failed gate attempts (G3 or pre-G4), then refresh; post-launch runs do not count. |
| Held-out run purposes | `r/evals` L8 vs `t/improvement-log` L16 "Purpose (G3 · before G4 · big change)". | Consistent. |
| File names and numbers | All 15 template headings (00 Progress, 00 Brief, 01–13) match `r/state` L11–25; every cross-reference was checked (for example "see 04 Platform", "Baseline (from 02)", "07 Golden dataset", "13 Runbook", "06 Agent build"); all 15 template files exist. | Consistent. A saved quick check is an exception; see L-2. |
| IDs | `r/state` L29–42 vs template columns (A1, B1, R1, AC1, E1, HC1, AR1, BM1, C1, RUN, Q, "B ID"). | Consistent. |
| Size rule | `S` L19, `r/gates` L23, `r/asking` L10/L26, `r/phase-1` L77, `t/brief` L10. | Consistent in the plugin, but the **root README contradicts it**. See M-4. |
| Lite approvals | `r/gates` L25 and L33. | Consistent. |
| Operations owner | `t/runbook` L5, `r/phase-4` L17/L33, `t/signoff-pack` L22. | Consistent. |
| Directory-safe check | `tools/check_directory_safe.py` | "OK: plugins/agentic-forge is clean". |

### New issues

| ID | Sev | Where | Quote | Problem | Suggested fix |
|---|---|---|---|---|---|
| M-1 | M | `r/gates` L10; `r/phase-3` L44, L48 vs `r/evals` L55 | gates: G4 "Passes when: The graded shadow sample meets the criteria, and the business metrics …"; phase-3 L44 "Before G4, run the held-out set once on the release version." | This is what is left of N-06. Only evals.md makes the pre-G4 held-out run a pass condition. An agent working from the gate table or the phase-3 G4 paragraph could pass G4 even though that run failed. | Add "and the held-out run on the release version meets the G3 conditions (`references/evals.md`)" to `r/gates` L10 and `r/phase-3` L48. |
| M-2 | M | `r/phase-1` L67 | "The missing parts (usually a test environment or test access) are not needed until Step 06: log each as a blocker (B) … due before Step 06" | The new bullet allows Build when Systems, Data and Security sum to 1–1.5 in any mix. That includes Security 0 (not informed) or Systems 0 (not known). Security input is needed before Step 06: in Full the risk contact co-approves G2 (`r/gates` L26), and `r/evals` L13 says to "Agree the handling of sensitive data with security before collecting". Scenario 2's security gap falls under this. | Say that a Security gap is due before Step 05 (or G2 in Full), and that Systems 0 (systems not known) does not qualify for this bullet. Alternatively, require Security ≥ 0.5 and Systems ≥ 0.5 for the bullet. |
| M-3 | M | `r/phase-1` L84–88 | Q1 "Mostly the same, a few judgment calls"; Q2–Q4 "tick all that apply" | (a) Nothing says how each Q1 option maps to Orchestration and Judgment. The middle option can be read as Orchestration 1, which fires rule 2 (Redirect); that would flip Scenario 3. (b) Nothing says whether an unticked item means "no" or "unknown". An unticked "will still exist in a year" read as Durability 1 fires rule 3 (Backlog); an unticked security item could score 0 or "?". (c) Value, which drives rule 3, is never asked; it is always inferred. | Add a short mapping: Q1 option 1 gives Orchestration 1 and Judgment 1; option 2 gives 2 and 2; option 3 gives 3 and 3. Add: "An unticked item counts as 'no' unless the user says they don't know; then score '?'." Add: "Value is inferred from volume and stated pain; mark it (inferred)." |
| M-4 | M | root `README.md` L80, L42–58, L91 (outside the plugin, but the public page) | "**Lite** (solo or internal) … **Full** (customer-facing or regulated)"; example "● Yes — lookups in ERP and email, order varies (Recommended)"; "They found 39 issues; all were fixed and re-checked." | (1) L80 brings back the old size rule that round-1 I-03 (H) removed: an internal agent that moves money reads as Lite. (2) The illustrative quick check marks a fact question "(Recommended)" and ends with a route question instead of the advisory next-step question. (3) The test summary is out of date (round 2 found 13 more issues). | Replace L80 with the risk rule from principle 6. Update the example to a current quick-check question without "(Recommended)". Change the test sentence to mention three rounds. |
| M-5 | M | `S` L25 vs `r/asking` L10–11 | SKILL: "2–4 options, the recommended one first and marked '(Recommended)'"; asking: "**Facts** … do not mark a recommendation." | SKILL.md is always loaded, but asking.md may not be. Read alone, SKILL.md brings back round-1 Q2: "(Recommended)" on the quick check's fact questions, which leads the user. | In `S` L25 write "for decisions, the recommended one first and marked '(Recommended)'; fact questions carry no recommendation". |
| L-1 | L | `r/asking` L8 vs `r/phase-1` L84, L87–88, `r/asking` L32 | "a label of 1–5 words" vs "Varies: reading, deciding and several tools in a changing order", "Security or compliance has given an early view" | Several canonical options break the label-length rule. Question tools with short labels may cut them off. | Shorten each label (for example "Varies case by case", "Security gave early view") and put the detail on the description line. |
| L-2 | L | `r/phase-1` L97 vs `r/state` L7, `S` L41; `r/gates` L17, `t/progress` L23 | "create the agent folder with 00 Progress … and 01 Fit scorecard. The Brief is added if the journey starts later"; status "advisory: ROUTE" | A saved quick check has no 00 Brief, but state.md says the folder starts with Progress and Brief. "advisory: ROUTE" is not in the status lists. "You decide" assumptions made during a quick check have no home without a Brief. | Add the exception to `r/state` L7, and add "advisory (quick check)" to the status values in `r/gates` L17 and `t/progress` L23. |
| L-3 | L | `r/phase-1` L85, L90; `t/fit-scorecard` L3 | "mark the other checks 'not scored'"; "Show in chat: the three totals" | After an early exit there are no totals, and the template only defines "(inferred)" and "?". | Add "not scored" to the template legend, and in step 3 say "totals, or 'not scored' after an early exit". |
| L-4 | L | `r/state` L14–15 | 02 owns "… guardrails, roles …"; 03 owns "… escalation, roles" | The same word is used for human role responsibilities (02) and the agent's specialist roles (03). | Write "role responsibilities" for 02 and "agent roles" for 03. |
| L-5 | L | `r/gates` L33, L36–40 | "a second person also approves: the business owner, or the G5 decision owner if that is the same person"; reopen list | (a) In Full, if one person is G2 approver, business owner and G5 owner and asks for an HC or BM change, no second approver is defined (the risk contact is required only for critical E, AC and AR changes). (b) Interaction design has no ID and reopens nothing. (c) After G5 the runbook's change process has no access re-check for an AR change. | In Full, name the risk contact as the fallback second approver. Give interaction design an ID or fold it into HC. Add an access re-check to the runbook's change steps. |
| L-6 | L | `r/asking` L18 vs `r/phase-1` L85 | "It may allow up to 4 related questions per call" | If all four quick-check questions go in one tool call, the early exit after Q1 cannot happen. | Add: "In the quick check, ask Q1 on its own first." |

There are no H issues. Nothing new contradicts the question counts, the option caps, the held-out attempt limit, the file names or the ID prefixes.

---

## 4. Verdict

**READY TO RELEASE.** No H issues are open.

- 15 of the 16 items carried over from round 2 are fully resolved. N-06 is partly resolved: the rule now exists but sits only in evals.md. N-13 is labelled outside the plugin.
- All three quick-check scenarios route as expected (Redirect, Build, Delay) under the current rules. Scenario 2 is now stable across the readings that flipped it in rounds 1 and 2.
- The latest edits are consistent across files on question count, option limits, gate reopen rules, the held-out attempt limit, file names and IDs.

Recommended before or soon after release, in this order (none blocks):

1. **M-5:** align SKILL.md's question rule with asking.md. This is a one-line change and prevents a round-1 bug from coming back.
2. **M-1:** add the pre-G4 held-out condition to `r/gates` and `r/phase-3`.
3. **M-3:** add the Q1-to-score mapping and say what an unticked item means. These are the two readings that could still flip Scenario 3.
4. **M-2:** keep the security gap out of "due before Step 06".
5. **M-4:** update the root README (size rule, example, test summary). It is the public page.

The L items can wait for 1.0.1.
