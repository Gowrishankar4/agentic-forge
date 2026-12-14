# Quick check — test summary (round 1, skill v1.0.0 draft)

Tester: an independent agent that read only the skill files and followed them on three scenarios with simulated users. No built-in question tool was available, so the numbered fallback in `references/asking.md` was used.

| Scenario | Expected | Actual | Result | Questions before verdict (limit 3) | Est. time | Technical / Business / Readiness |
|---|---|---|---|---|---|---|
| 1 Nightly POS sales summary | Redirect | Redirect | PASS | 3 | 1.5–2 min | 10/15 · 13/15 · 4/5 |
| 2 AP invoice exceptions | Build | Build | PASS (borderline, see issue 1) | 3 (+1 offer after verdict) | 2.5–3.5 min | 14/15 · 14/15 · 4/5 |
| 3 Hospital billing inbox triage | Delay | Delay | PASS | 3 | 2–3 min | 11/15 · 11/15 · 1/5 |

## Issues found (fixed in the release — see FIXES.md)

1. Readiness checks combine two facts but score 0/1; strict vs lenient reading flips Scenario 2 between Delay and Build.
2. "(Recommended)" on fact-finding questions nudges users toward wrong answers.
3. "Mixed" simpler-fix result has no route; the simpler-fix result does not clearly override high scores (Scenario 1 scored 10/15 technical while plainly not agent-shaped).
4. Route thresholds undefined; some score combinations match no route; route precedence missing.
5. Three questions cannot cover fifteen checks; unasked checks score as "missing"; no "inferred" marking.
6. No next step after Redirect, Delay or Backlog.
7. Link between quick-check verdict, gate G1 and the full journey unclear (approver, folder, re-scoring).
8. Fallback has no multi-select for "tick what is in place".
9. Process knowledge passes with no written procedure, though Step 06 builds from one.
10. Regulated data and size (Lite/Full) not recorded in the quick check.
11. Minor: scorecard title without an agent name; owner/date column hard to fill; how much of the scorecard to show in chat.
