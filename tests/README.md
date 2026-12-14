# Test proof

Agentic Forge was tested before release by independent agents that read only the skill files and followed them with simulated users. Nothing in these tests calls real systems: eval and shadow numbers in the full journey are simulated and labelled that way. All companies, people and cases are fictional.

| Round | What | Result | Files |
|---|---|---|---|
| 1 | Quick check on three scenarios (expected Redirect, Build, Delay) | 3/3 routes correct; 11 issues found | `quick-check/` |
| 1 | Full journey, all 13 steps and 5 gates, on a fictional invoice-exception agent, including a criteria change after lock, a failed improvement round, a corrected label and a no-go at G5 | 13/13 steps and 5/5 gates followed with evidence; 28 issues found (6 high) | `full-journey/` |
| — | Every round-1 issue fixed | 39 fixes | `FIXES.md` |
| 2 | Regression: every round-1 issue re-checked; quick-check scenarios re-run | 34 of 39 resolved, 4 partly; 13 new issues (2 high); scenarios 2 of 3 | `round-2/` |
| — | Round-2 issues fixed | 13 fixes | `FIXES.md` |
| 3 | Confirmation: remaining items re-checked; all three scenarios re-run | Ready to release: 15 of 16 resolved, 3/3 scenarios correct, 0 high; 5 medium fixed after | `round-3/` |

Round-1 files show the skill as it was before the fixes (for example, older file names in the generated agent folder).
