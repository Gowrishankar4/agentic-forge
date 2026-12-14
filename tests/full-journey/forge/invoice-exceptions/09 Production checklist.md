# Production checklist — invoice-exceptions

> SIMULATED TEST. Nothing was deployed; entries show what the record would look like.

| Item | Done | Who | Date |
|---|---|---|---|
| Connectors promoted to production | yes — erp-ap, mailbox, contract list, cost-centre list (`05 Platform.md`) | Sam Becker | 2027-02-02 |
| Runtime promoted, logs and limits on | yes — 20 tool calls, 120 s, EUR 0.50 per case; logs kept 7 years | Sam Becker | 2027-02-02 |
| Agent promoted (instructions, skills, tools, knowledge version) | yes — agent v0.8 (after criteria v2), model MODEL_VERSION_1 | Sam Becker | 2027-02-04 |
| Production access granted, matching the access rights | yes — SVC_AP_AGENT per AR1–AR5 (`06 Acceptance criteria.md`) | Hana Kim (IT security) | 2027-02-03 |
| Integrations and triggers live | yes — 15-min queue poll; in shadow mode writes cards to a shadow queue only | Sam Becker | 2027-02-04 |
| User interface ready | yes — recommendation card in shadow review queue | Sam Becker | 2027-02-04 |
| Access controls checked | yes — test: send email → refused; edit vendor master → refused; read bank field → refused | Hana Kim | 2027-02-04 |
| Cost limits and alerts set | yes — daily cap EUR 60; alert at 80 % | Sam Becker | 2027-02-04 |
| Smoke test on real cases passed | yes — 5/5 (simulated) | Lena Ortiz | 2027-02-05 |

## Smoke test

(simulated; live references only, no case content)

| Case | Result | Notes |
|---|---|---|
| LIVE-SM-1 (PM) | pass | TOL within 1 % / EUR 250 |
| LIVE-SM-2 (PM) | pass | Escalated to buyer, +3.1 % |
| LIVE-SM-3 (MPO) | pass | Correct cost-centre owner |
| LIVE-SM-4 (DUP) | pass | Linked original, hold recommended |
| LIVE-SM-5 (OTH) | pass | Non-EUR → escalated (R10) |
