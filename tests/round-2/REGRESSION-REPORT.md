# Round 2 — Regression report, Agentic Forge

- **Skill under test:** `plugins/agentic-forge/skills/agentic-forge/` (SKILL.md, references ×9, templates ×15), plugin.json v1.0.0. No skill file was edited.
- **Baseline:** round-1 issues Q1–Q11 (`tests/quick-check/SUMMARY.md` + scenario files) and I-01–I-28 (`tests/full-journey/TEST-REPORT.md` §3). `tests/FIXES.md` was read but every claim was checked against the current text.
- **Method:** independent reading of every file; cross-file greps for old terms ("full set", "smallest", "customer-facing", old file numbers, "never copy"); re-run of the three quick-check scenarios with the round-1 personas, following only the current Phase-1 and asking rules. No question tool assumed (numbered fallback), as in round 1.
- **Path shorthand:** `S` = SKILL.md, `r/` = references/, `t/` = templates/.

---

## (a) Status of all 39 round-1 issues

Totals: **RESOLVED 34 · PARTLY 4 (Q1, I-06, I-07, I-13) · NOT RESOLVED 0 · NEW PROBLEM INTRODUCED 1 (Q8)**. The Q1 fix also caused a new problem (N-01).

### Quick-check issues

| # | Issue (short) | Status | Evidence (current text) |
|---|---|---|---|
| Q1 | Compound readiness checks, 0/1, Scenario 2 flips | **PARTLY / NEW PROBLEM** | `r/phase-1` L48–56: "Score each 1 (in place), 0.5 (partly) or 0 (missing)" with a definition per level. The reading is now settled for Systems, Data access and People, but Security still turns on whether "asked us to bring them the design" is "an early view given" (1) or "Informed, no view yet" (0.5) — and at the threshold "readiness 4 or more" that one half-point still flips Scenario 2 (Build 4.0 vs Delay 3.5). The quick-check tick list has no "early view" item, so the strict result is 3.5 → Delay. See re-run 2 and N-01. |
| Q2 | "(Recommended)" on fact questions | RESOLVED | `r/asking` L11: "**Facts** … do not mark a recommendation. If the user already said something that answers it, put that option first and say '(from what you said)'." L10: "Recommend what fits the facts, not the smallest option". |
| Q3 | "Mixed" had no route; simpler fix did not override scores | RESOLVED | `r/phase-1` L20: "This result **overrides the scores below**: the route is Redirect." L21: "Score the fit below **for the judgment steps only**." Route rule 2: "Orchestration or Judgment scores 1 → **Redirect**". `t/fit-scorecard` L10 matches. |
| Q4 | Thresholds undefined, no precedence | RESOLVED | `r/phase-1` L60–68 "Route — checked in this order", rules 1–5, rule 5 a catch-all ("Otherwise → **Backlog**"), so every combination has a route. L70: "starting point; the G1 approver decides". |
| Q5 | 3 questions vs 15 checks; no inferred marking | RESOLVED | `r/phase-1` L82–86: three named standard questions; "Mark every score that was not asked directly '(inferred)'"; L58: "'?' if unknown. A '?' scores 0 and is listed as a gap". (But the questions themselves are now compound — N-03.) |
| Q6 | No next step after Redirect/Delay/Backlog | RESOLVED | `r/phase-1` L88–92: next-step question per route ("Delay → save the gaps with owners, and suggest a simpler interim fix"; "Redirect → offer to outline the simpler fix"; "Backlog → offer to save it"). |
| Q7 | Quick check vs G1 / full journey unclear | RESOLVED (link); saving location still loose → N-05 | `r/phase-1` L88: "The verdict is **advisory**; a quick check has no approver." `S` L42: "carry the scorecard over as the Step 01 draft … The quick-check verdict is advisory; G1 is the decision." |
| Q8 | No multi-select in fallback | **NEW PROBLEM INTRODUCED** | `r/asking` L13/L19 add "tick all that apply" with "options numbered 1–4 (or 1–5 for 'tick all that apply')". But `r/phase-1` L85 lists **seven** tick items ("procedure written, experts with time, real cases, test environment, system access, named owner, security informed"), which exceeds the 1–5 fallback cap and the 4-option limit of a built-in question tool. `r/asking` L31's own example has a different five-item list. See N-02. |
| Q9 | Process knowledge passed with nothing written | RESOLVED | `r/phase-1` L53: "1 = A written procedure exists (or experts commit to write one in Step 02) · 0.5 = Experts can explain it, nothing written". |
| Q10 | Size and regulated data not recorded | RESOLVED | `r/phase-1` L74–76 "Size and sensitive data … Record both on the scorecard"; `t/fit-scorecard` L42–45. |
| Q11 | Scorecard name; owner/date column; how much to show | RESOLVED | `r/phase-1` L94: "a saved quick check uses the idea's working name as the agent name"; `t/fit-scorecard` L34: "Gap — owner (or role) — due"; `r/phase-1` L87: "Show in chat: the three totals, the simpler-fix result, the route and the two or three reasons … Keep the full scorecard for the file." |

### Full-journey issues

| # | Sev (r1) | Status | Evidence (current text) |
|---|---|---|---|
| I-01 | M | RESOLVED | `r/state` L7: "Files are named by the step that creates them, so the number always means the same thing"; table L11–25 lists all 15 names (00 Progress … 13 Runbook). Every template heading matches (e.g. `t/acceptance-criteria` "# 05 Acceptance criteria"), and every cross-reference uses the new numbers ("see 04 Platform", "Baseline (from 02)", "13 Runbook"). Minor: extension `.md` still not stated. |
| I-02 | M | RESOLVED | `S` L41: "Create the folder with only the Progress file and the Brief … every other file is created when its step starts." `r/state` L7 says the same. |
| I-03 | H | RESOLVED | `S` L19 principle 6: "Full if the agent can move money, touch personal data, act for customers or change an audited control … When unsure, recommend Full." Same rule in `r/gates` L23, `r/asking` L10 ("not the smallest option"), example L25 "Full — it approves payments … (Recommended)", `t/brief` L10, `r/phase-1` L76. No trace of "customer-facing"/"solo or internal" left. |
| I-04 | L | RESOLVED | `S` L40 asks "working name, the idea in one sentence, who asked for it, the business owner … the experts and the time they can give … for Full the risk or compliance contact"; L41: "ask the business owner to approve it". |
| I-05 | M | RESOLVED | `r/asking` L9: "'Other — type your own' line added after the options (it does not count toward the four)"; `r/phase-1` L72: "the four routes … plus 'Other'". |
| I-06 | M | **PARTLY** | Fixed: `r/asking` L14 "record it as an assumption with an ID in the Brief (A1, A2 …)"; `r/state` L33 "A … 00 Brief". Not fixed: `t/requirement-document` L45 still has "## Assumptions", and `r/phase-2` L13 still says the Requirement document "covers: … assumptions and open questions". Two homes remain. |
| I-07 | H | **PARTLY** | Fixed: `r/gates` L15 "The **gate table in the Progress file owns every gate decision** … Other files point to it"; `r/state` L48 declares Progress and Sign-off pack summaries; `t/golden-dataset` L23 "Weights come from 05 … not copied here". Not fixed: `t/requirement-document` L35–42 still has a Roles table with a **Person** column for Business owner, Expert and Risk or compliance — the same facts `r/state` L12 gives to 00 Brief ("owner, experts, approvers, risk contact"); `r/state` L14 also lists "roles" as owned by 02. |
| I-08 | M | RESOLVED | `r/state` L27–44 full ID table (R, Q, A, B, AC, E, HC, AR, BM, C, RUN, G) and "Improvement rounds are written 'Round 3', never with a prefix". Templates carry HC1, AR1, BM1, B1, A1, R1, C1 columns. |
| I-09 | M | RESOLVED | `r/evals` L5–8 "Two sets, always named: Improvement set … Held-out set"; used consistently in `r/phase-3` L17, `r/phase-5` L28, `t/runbook` L18, `t/improvement-log` L7/L14. Grep for "full set"/"full golden" returns nothing. |
| I-10 | H | RESOLVED (two loose ends → N-06, N-09) | `r/evals` L22: "at least 10 held-out cases per case type, and at least 20 where the target is 95 % or higher"; L24 report counts, "With n cases, one failure moves the rate by 100 ÷ n points"; L49–51 failed-G3 rule: "Run the held-out set again at most twice more … refresh it". |
| I-11 | M | RESOLVED | `r/evals` L37: "weighted pass rate = sum of the weights of the checks passed ÷ sum of the weights of all checks"; worked example L39 (9 ÷ 12 = 75 %, arithmetic checked). |
| I-12 | L | RESOLVED | `t/golden-dataset` L14 column "Error types possible (E IDs)"; `r/evals` L17 "Weights are looked up from the acceptance criteria, never copied." |
| I-13 | H | **PARTLY** | Fixed: (a) `r/gates` L33 "the G2 approver approves, but never alone if they asked for the change; then the business owner … approves too"; (b) "In Full, any change to a critical error, a target or the access rights also needs the risk or compliance contact"; (d) L35 dataset relabel + version; (c) L36 "a change to a target, error type, weight or grader sets G3 to 'needs re-approval', and G4 too … G2 itself is not reopened". Still open: changes to **HC, AR or BM** reopen no gate (an access-right change affects Step 09 and G4/G5; a BM change affects G4), and in **Lite** ("the user may approve every gate", L25) requester = G2 approver = business owner = G5 owner, so "never alone" cannot be met and is silently self-approval. See N-04. |
| I-14 | H | RESOLVED | Consistent across `S` L53/L56 ("planned before G5 … carried out after it"), `r/phase-4` L5–7 "First: draft the rollout plan and name the runbook owners", `r/phase-5` L3, `r/state` L24–25 ("Step 11 (drafted for G5)"), `r/gates` L11, `t/progress` L39, `t/signoff-pack` L18, `t/runbook` L3. Small naming gap → N-08. |
| I-15 | M | RESOLVED | `t/progress` L15 "Route (G1 only)" column; L23 "not passed (date, reason) … Earlier attempts stay in the table as their own rows"; `r/gates` L17. |
| I-16 | H | RESOLVED | `r/phase-2` L42 BM marked "**measurable in shadow** … or **confirmed in rollout**"; `r/phase-3` L48 G4 uses only the former, the latter "recorded as a projection … listed as an open risk (B)"; `r/gates` L10; `t/acceptance-criteria` L35; `t/shadow-scorecard` L17–22; `r/phase-5` L15. |
| I-17 | M | RESOLVED | `r/phase-3` L40: "a **graded sample** per case type, at least 30 cases per type or all of them if fewer. Estimate the expert hours … against the time set aside in the Brief"; `t/shadow-scorecard` L8–9. |
| I-18 | M | RESOLVED (pass condition missing → N-06) | `r/evals` L55: "put about one in five into the held-out set … Before G4, run the held-out set once more on the release version"; `r/phase-3` L42, L44. |
| I-19 | M | RESOLVED | New `t/agent-build.md` ("Every change raises the version"); `r/state` L18; `S` L62; `t/progress` L9 "(see 06 Agent build)"; `t/runbook` L18. |
| I-20 | M | RESOLVED | `r/gates` L19: "from the approver's own words, either in the conversation or in a written record the user names (an email or meeting minutes, with its date or reference)". |
| I-21 | M | RESOLVED | `t/brief` L9 "Risk or compliance contact (Full only): name — co-approves G2 and G5"; `S` L40; `r/gates` L26. |
| I-22 | L | RESOLVED | `t/requirement-document` L16 "Quality — measured later, on the shadow rubric"; `r/phase-2` L11. |
| I-23 | L | RESOLVED | `r/phase-1` L52: Systems "1 = known **and** a test environment exists · 0.5 = Known, no test environment yet". |
| I-24 | L | RESOLVED | `r/asking` L12: "offer 2–3 suggestions to click, plus 'Other' for typing." |
| I-25 | L | RESOLVED | `r/phase-3` L26: "raise the lowest-scoring case type by less than one percentage point … Reruns forced by a criteria change or by new shadow cases … do not count against the round budget"; `t/improvement-log` L4, L12. |
| I-26 | L | RESOLVED | `t/progress` L10 "Open questions: (Q IDs, owner, due — details in 02 Requirement document)"; `r/state` L58. |
| I-27 | L | RESOLVED | `S` L20: "no personal data about customers, suppliers or cases … Staff names appear only for roles and approvals." |
| I-28 | L | RESOLVED | `r/evals` L12: "Step 06 may use a few invented cases … from Step 07 on, the dataset holds real cases only"; `r/phase-3` L7. |

Consistency checks requested by the brief:

| Check | Result |
|---|---|
| "Improvement set" / "held-out set" naming | Consistent in all 6 places that use it. "eval set" appears only as a reusable-part label (`r/phase-5` L35, `t/progress` L51) — harmless. |
| ID prefixes | One table (`r/state`), all templates match. |
| File names "00 Progress" … "13 Runbook" | All 15 template headings and every cross-reference match `r/state`. |
| G5 ordering (rollout/runbook drafted first) | Consistent in 8 files (see I-14). |
| Change rule | One copy only (`r/gates`), referenced from `S`, `r/phase-2`, `r/state`. Gaps listed in I-13/N-04. |
| Size by risk | Same four-part rule in `S`, `r/gates`, `r/asking`, `r/phase-1`, `t/brief`. |

---

## (b) Quick-check re-runs (current rules)

Format used: no question tool, so `r/asking` L19 fallback — one question per message, numbered options, "Other — type your own" on its own line; fact questions carry no "(Recommended)" and put a matching option first with "(from what you said)". The three standard questions are those of `r/phase-1` L83–85. Because those questions bundle several facts (N-03), each was asked as one clickable question with bundled options; Q3 was asked as tick-all **with all seven items**, which already breaks the 1–5 cap (N-02) — noted, not hidden.

### Scenario 1 — Nightly POS sales summary (expected Redirect)

Opening: *"Is this agent-shaped? Every night we copy yesterday's sales totals from our POS export into a Google Sheet and email the store managers a summary."*

| # | Question and options (as shown) | Persona answer |
|---|---|---|
| Q1 The work | "What happens each night, and what changes from night to night?" 1 Same steps every night (from what you said) — export, paste, email a fixed table · 2 Odd rows need fixing by someone · 3 Someone reads the data and decides what to write · Other | 1 — "Same columns for years; the email is the same table every night." |
| Q2 The value | "How often, and what does a wrong summary cost?" 1 Nightly, low cost, managers spot errors, will continue · 2 Nightly, wrong numbers drive ordering or staffing · 3 Occasional or likely to change soon · Other | 1 — "Information only; managers would ask me." |
| Q3 Readiness (tick all) | 1 Procedure written · 2 Experts with time · 3 Real cases · 4 Test environment · 5 System access · 6 Named owner · 7 Security informed · Other | "5, 6" |

Scores: simpler-fix test → **every step fixed** (export, append, compare, templated email). Technical (inferred where not asked) 10/15 (Orchestration 1, Judgment 1). Business 13/15 (Value 2 inferred, Durability 3). Readiness 2/5 (Systems 0.5 · Process knowledge 0.5 inferred · Data 0.5 · People 0.5 · Security 0 "?"). Size: Lite. Sensitive data: no.

Route: **Redirect — rule 1** ("Simpler-fix result is 'simpler fix' → Redirect"); rule 2 would also fire. Advisory verdict shown as totals + 3 reasons. Next-step question (`r/phase-1` L91): "1 Outline the simpler fix (Recommended) · 2 Save the scorecard · 3 No thanks · Other". Persona: 1.

**PASS.** Awkward: Q2 and Q3 were wasted after Q1 already decided the route (N-07).

### Scenario 2 — AP invoice exceptions (expected Build)

Opening: *"Should this be an agent? … about 400 supplier invoice exceptions a week — price mismatches, missing purchase orders, duplicate invoices. Someone checks the ERP, emails the supplier or buyer, and decides to approve, hold or reject."*

| # | Question and options | Persona answer |
|---|---|---|
| Q1 The work | "After the ERP's own checks, how is an exception settled?" 1 Look up, chase people, weigh replies, decide (from what you said) · 2 Fixed rules decide every case · 3 Each case is unique, needs a senior clerk · Other | 1 — "ERP auto-approves small tolerances and blocks exact duplicates; the rest needs PO/receipt history, chasing, reading replies." |
| Q2 The value | "Volume, cost of a mistake, and what catches it?" 1 ~400/week (from what you said), mistakes caught by the payment approval run · 2 ~400/week, nothing catches mistakes · 3 Low volume or process ending · Other | 1 — "Approvals still go through the payment approval run." |
| Q3 Readiness (tick all) | same 7 items | "1, 2, 3, 6, 7" — "Security asked us to bring them the design. I don't know about an ERP test environment; IT would know. ERP access for the agent not requested." |

Scores: simpler-fix → **mixed** (tolerances and exact duplicates stay ERP rules); fit scored on judgment steps. Technical 15/15 (Orch 3, Judgment 3, Steer 3, Verifiable 3, Definability 3). Business 14/15 (Value 3 inferred from volume, Volume 3, Error tolerance 2, Controls 3, Durability 3 inferred). Readiness, by the current definitions:

| Check | Score | Why |
|---|---|---|
| Systems | 0.5 | ERP and email known; test environment not ticked ("Known, no test environment yet") |
| Process knowledge | 1 | Written procedure |
| Data access | 0.5 | Real redacted cases yes; test access to systems not ticked ("One of the two") |
| People | 1 | Owner + experts 4 h/week |
| Security and compliance | 0.5 | Ticked "security informed"; "bring us the design" is a request, not "an early view given" |
| **Total** | **3.5** | |

Size: Full (moves money / audited control). Sensitive data: yes (supplier and bank data).

Route: rules 1–3 do not fire; rule 4 (15 ≥ 11, 14 ≥ 10) → readiness 3.5 < 4 → **Delay — rule 4b.** Next-step question: "1 Save the gaps with owners (Recommended) · 2 Start the full journey anyway; G1 decides · 3 Not now · Other".

**FAIL against the expected Build.** The only way to reach Build is to score Security 1 on "asked us to bring them the design", which the 1-level definition ("Informed **and** an early view given") does not support, and the tick list cannot capture. Note the result is defensible on substance (no test environment, no ERP access), so the fix is a decision, not just wording: either the expectation is Delay, or the readiness rule should not delay Phase 2 for gaps that only block Step 06+ (test environment, test access). See N-01.

### Scenario 3 — Hospital billing inbox triage (expected Delay)

Opening: *"Is a support-triage agent a good idea for our hospital's patient billing inbox? ~1,500 emails a month."*

| # | Question and options | Persona answer |
|---|---|---|
| Q1 The work | "What does handling one email involve today?" 1 Sort into queues only, no lookups · 2 Look up the account and claim, then answer or route · 3 Staff resolve most emails end to end · Other (no "(from what you said)" — the opening message does not say) | 2 — lookup, balance and claim status, answer simple ones or route to insurance, financial assistance, refunds; complaints to the manager. |
| Q2 The value | "Volume, cost of a mistake, and what catches it?" 1 ~1,500/month (from what you said), errors costly, nothing reviews replies · 2 ~1,500/month, errors cheap and caught · 3 Low value or ending soon · Other | 1 — "Backlog is our biggest complaint driver." |
| Q3 Readiness (tick all) | same 7 items | "6" — "Nothing written; two senior reps know it but have no time; patient data, compliance not contacted." |

Scores: simpler-fix → **mixed** (routing alone = one model call; lookup-then-answer needs an agent). Technical 12/15 (Orch 2, Judgment 2, Steer 3 — experts can describe it in words, Verifiable 3, Definability 2). Business 11/15 (Value 3, Volume 3, Error tolerance 1, Controls 1, Durability 3 inferred). Readiness 1.5/5 (Systems 0.5 inferred · Process knowledge 0.5 · Data 0 · People 0.5 · Security 0). Size: **Full** (personal data, acts for customers). Sensitive data: yes (patient data).

Route: rule 3 does not fire (Value 3, Durability 3); rule 4 (12 ≥ 11, 11 ≥ 10) → readiness 1.5 < 4 → **Delay — rule 4b**, gaps listed with roles. Next-step question: "1 Save the gaps with owners (Recommended) · 2 Outline an interim routing-only model call · 3 Not now · Other".

**PASS.** Stable: Technical stays ≥ 11 even if Steerability is scored 2 (11); business 11 has one point of headroom.

| Scenario | Expected | Actual | Rule | Questions | Result |
|---|---|---|---|---|---|
| 1 POS summary | Redirect | Redirect | 1 | 3 + next step | PASS |
| 2 AP exceptions | Build | **Delay** | 4b (readiness 3.5) | 3 + next step | **FAIL** |
| 3 Billing triage | Delay | Delay | 4b (readiness 1.5) | 3 + next step | PASS |

---

## (c) New issues

| ID | Sev | File | Quote | Problem | Suggested fix |
|---|---|---|---|---|---|
| N-01 | **H** | r/phase-1 L48–56, L66–67, L85 | "readiness 4 or more → **Build**"; Security "1 = Informed **and** an early view given"; tick list "security informed" | With half-points, a well-prepared case missing only a test environment and test access (things Phase 2 does not need) scores 3.5 and is Delayed. The quick-check tick list has no item for "early view" or "systems known", so Security and Systems are capped at 0.5 unless inferred. Scenario 2 now routes Delay. | Decide the intent. Either (a) treat gaps that only block Step 06+ (test environment, test access) as Build with blockers logged, or (b) lower the Build threshold to 3.5, or (c) add "security gave an early view" to the tick list and state how each tick maps to the five checks. Then update the Scenario 2 expectation. |
| N-02 | **H** | r/phase-1 L85 vs r/asking L13, L18–19, L31 | "procedure written, experts with time, real cases, test environment, system access, named owner, security informed" vs "options numbered 1–4 (or 1–5 for 'tick all that apply')" | Seven tick items cannot be asked in one question in either format (fallback cap 5; built-in tool 4 options). The asking.md example uses a different five-item list. The mandatory third quick-check question is unaskable as written. | Reduce to ≤ 4 items per question (e.g. split into "People and process" and "Data, systems, security" in one tool call of two questions), or raise the cap for tick-all and say the tool path uses two questions. Make asking.md's example the same list. |
| N-03 | M | r/phase-1 L83–84 vs r/asking L7–8 | "**The value:** volume, the cost of a wrong result, the checks that catch mistakes, and whether the process will last" vs "One short question, one topic" | The first two standard questions each bundle 2–4 facts; as click questions they force bundled options (as round 1 had to), and "step by step" cannot be answered by a click. No option sets are given, so every agent invents its own. | Give the canonical options for Q1 and Q2 (as in the re-runs above), and say bundled options are allowed for the quick check only. |
| N-04 | M | r/gates L25, L33, L36 | "the user may approve every gate"; "never alone if they asked for the change"; "a change to a target, error type, weight or grader sets G3 to 'needs re-approval'" | (1) In Lite one person can hold every role, so "never alone" is impossible to meet and nothing says what to do. (2) Changes to HC, AR or BM reopen no gate, though AR drives Step 09 access and BM drives G4. (3) "never alone if they asked … then the business owner approves too" reads as both "sometimes alone" and "always two". | State the Lite case ("in Lite the user approves; record that the requester approved their own change"). Add: AR change → re-check Step 09 and G4/G5; BM change → G4 needs re-approval; HC change → G4/G5. Rewrite step 2 as "Always two approvals: the G2 approver and the business owner; if one person holds both, the G5 decision owner." |
| N-05 | M | r/phase-1 L90, L94 vs r/state L7, S L39 | "Delay → save the gaps with owners"; "Save a scorecard only if the user wants to; a saved quick check uses the idea's working name" vs "At the start, create only 00 Progress and 00 Brief" | A saved quick check (Delay/Backlog) has no defined home: making a folder needs the start questions and a Progress file; saving only 01 Fit scorecard breaks "read Progress first". The working name is never asked in a quick check. | Say: "Save a quick check as `forge/WORKING-NAME/` with 00 Progress (blockers = gaps, G1 not started) and 01 Fit scorecard; ask the working name as one click question with 2–3 suggestions." |
| N-06 | M | r/phase-3 L44, r/gates L10, r/evals L51 vs t/improvement-log L14 | "Before G4, run the held-out set once on the release version"; "Run the held-out set again at most twice more"; "at most three before the held-out set is refreshed" | The pre-G4 held-out run has no pass condition (G4's criteria mention only the shadow sample), and nothing says what happens if it fails. The three-run cap is a retry rule in evals.md but a general cap in the template; G3 + pre-G4 + one big post-launch change already uses three. | Add to G4: "and the pre-G4 held-out run meets every target with zero critical errors; if not, G4 is not passed — return to Step 08". Say whether the cap counts all held-out runs or only G3 retries, and make evals.md and the template agree. |
| N-07 | L | r/phase-1 L82–87 | "Ask three standard questions" | No short-circuit: when Q1 shows every step fixed (Scenario 1), the user still answers value and readiness questions that cannot change the route. Awkward for real users of a "two-minute" check. | "If Q1 shows every step is fixed, skip to the verdict (rule 1); mark the rest 'not scored'." |
| N-08 | L | r/phase-4 L17, L33; t/signoff-pack L22 vs t/runbook L3–4 | "a named operations owner (from the runbook draft)" vs runbook fields "Technical lead", "Expert lead" | The runbook has no "operations owner"; G5's five-line summary asks for one. | Name the operations owner as the technical lead, or add the field to the runbook. |
| N-09 | L | r/evals L24 vs r/phase-3 L30 | "treat it as indicative" vs "G3 passes when every accuracy target is met (with the case count shown)" | Unclear whether an under-sized held-out set can pass G3 or only inform the approver. | Add "the approver may pass G3 on an indicative result only with the reason recorded; otherwise add cases first." |
| N-10 | L | r/gates L7, t/progress | G1 "passes when the approver confirms a route: Build, Delay, Redirect or Backlog" | No rule for resuming a Delayed agent when the gaps close (re-score readiness? new G1 row?). | "When the Delay gaps close, re-score readiness and record a new G1 row." |
| N-11 | L | r/phase-1 L58 vs L52–56 | "'?' if unknown. A '?' scores 0" | Half-known checks (systems known, test environment unknown) can be read as 0.5 or as "?" = 0. In Scenario 2 that alone is the difference between 3.5 and 3.0. | "Score the parts you know; '?' only when nothing about the check is known." |
| N-12 | L | t/requirement-document L35–45; r/phase-2 L13 | "## Roles … Person"; "## Assumptions" | Leftovers of I-06/I-07 (see table): duplicated people and a second assumptions home. | Replace with "Roles and assumptions: see 00 Brief". |
| N-13 | L | tests/full-journey/forge/… | "01 Brief.md", "02 Fit scorecard.md" | Round-1 artefacts use the old numbering; if shipped as an example they contradict `r/state`. Not part of the plugin. | Regenerate or label as round-1 output. |

Not found: no contradiction on improvement/held-out naming, ID prefixes, file numbering, size rule, or G5 ordering.

---

## (d) Verdict

**Not ready to release — close.** All six round-1 high-severity issues are fixed and the fixes are consistent across files (G5 ordering, size by risk, held-out sizing, BM split, one owner for gate decisions, change-rule approvals and dataset). 34 of 39 issues are fully resolved, 4 partly, 1 fix introduced a new problem, and none were ignored.

Two things block release, both in the quick check — the entry point most users meet first:

1. **N-02:** the mandatory readiness question has seven tick items, which neither the fallback (max 5) nor a question tool (max 4) can show.
2. **N-01:** under the new half-point scoring, Scenario 2 (the reference Build case) now comes out **Delay**, 3.5 vs the threshold of 4. Decide whether that is intended; then change either the rule or the expected result.

Fix those two, tidy N-04–N-06 (Lite self-approval and HC/AR/BM in the change rule; where a saved quick check lives; a pass condition for the pre-G4 held-out run), and run Scenario 2 again before release. The L items can wait for a later version.
