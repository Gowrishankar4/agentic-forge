# Runbook — invoice-exceptions

> SIMULATED TEST.

- **Technical lead:** Sam Becker (IT integration lead)
- **Expert lead:** Lena Ortiz (senior AP specialist)
- **Named before launch on:** 2027-02-25 (launch 2027-03-08)

## Regular checks

| Check | How often | Who | Threshold |
|---|---|---|---|
| Sampled case review on the rubric | Weekly, 30 live cases stratified by type | Lena Ortiz, Tomás Varga | Each type ≥ its target in `06 Acceptance criteria.md`; any critical error → rollback (`12 Rollout plan.md`) |
| Quality drift | Weekly, from the sample + clerk reject rate | Lena Ortiz | Sample score down ≥ 3 points vs 4-week average, or reject rate > 10 % → investigate |
| Cost per case | Daily | Sam Becker | Alert at EUR 0.40; rollback trigger above EUR 0.50 for three days |
| Volume | Daily | Sam Becker | Alert above 600 exceptions/week or below 200 |

## Every change (instructions, tools, skills, knowledge, model version)

1. Rerun the full golden dataset; the held-out set for big changes (model version, new tool, new case type).
2. No new critical errors, no open regressions.
3. Record the run and the change in the improvement log (`08 Improvement log.md`).
4. Release through the normal release process (IT change ticket, approved by Sam Becker; criteria-relevant changes follow the change rule).

## When the business process changes

Update the written procedure (AP-PROC-12) and the agent's instructions together, and add golden cases for the change. Policy parameters (e.g. tolerance) change only through the criteria change rule.

## Incidents

When the rollback trigger fires: Priya Raman pulls the kill switch; Sam Becker preserves logs for the affected runs; Lena Ortiz reviews all cards from the last 48 h; the failing case becomes a golden case; Daniel Okafor is informed the same day for any E1–E4. Contacts are in the AP team directory (not stored here).
