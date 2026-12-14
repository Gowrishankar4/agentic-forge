# Platform — invoice-exceptions

> SIMULATED TEST. Fictional.

## Connectors

| Source system | Connector | Tools it offers | Exists already or new |
|---|---|---|---|
| ERP | erp-ap connector (service account SVC_AP_AGENT) | get_exception_case, get_goods_receipt, find_prior_invoices, find_requester (GR part), write_recommendation | New — first agent on the platform |
| Email (shared AP mailbox) | mailbox connector | search_ap_mailbox, create_email_draft (no send scope) | New |
| Contract price list (shared drive spreadsheet) | file connector, read-only | get_contract_price | New |
| Cost-centre owner list (finance master data export) | file connector, read-only, weekly refresh | find_requester (owner part) | New (added Round 5) |
| Eval snapshots | test connectors returning frozen case packs | same tool names as above | New — used in Steps 07–08 |

## Runtime

Sandboxed container per run in Northwind's EU cloud tenant; no internet except the model API; per-run logs (tool calls, reasoning trace, cost) kept 7 years for audit (R9). Limits: 20 tool calls, 120 s, EUR 0.50 per case; on breach the card says "not prepared".

## Hosting

Model through the provider's API under the company's enterprise agreement (pinned model version MODEL_VERSION_1); orchestration self-hosted in the company's EU cloud tenant. Why: finance data rules require EU residency and audit logs under company control; IT already operates containers.

## Shared platform

This is the first agent on the platform. Reusable for the next agent: erp-ap connector, mailbox connector, runtime, eval harness with snapshot test connectors, the criteria framework (`06 Acceptance criteria.md` structure). Nothing existed before.
