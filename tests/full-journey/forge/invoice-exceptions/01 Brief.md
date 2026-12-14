# Brief — invoice-exceptions

> SIMULATED TEST. Fictional company (Northwind Components) and fictional people. No real data.

- **Working name:** invoice-exceptions (Supplier invoice exception agent)
- **The idea in one sentence:** An agent that prepares a resolution for each supplier invoice exception that fails the ERP three-way match (price mismatch, missing PO, duplicate, other) so an AP clerk only reviews and applies it.
- **Who asked for it:** Priya Raman, accounts payable lead
- **Business owner (one named person):** Priya Raman (AP lead)
- **Experts and their time set aside:** Lena Ortiz (senior AP specialist) — 4 h/week · Tomás Varga (procurement analyst) — 4 h/week
- **Approvers:** G1 Priya Raman · G2 Priya Raman · G3 Priya Raman · G4 Priya Raman · G5 Daniel Okafor (finance controller)
- **Size:** Full (finance controls, payments; see assumption A1)
- **Folder location:** `forge/invoice-exceptions/` (test copy: `tests/full-journey/forge/invoice-exceptions/`)
- **Started:** 2026-12-14
- **Brief approved:** Priya Raman, 2026-12-14 (TRANSCRIPT Start-5)

## Assumptions

(Answers where the user said "you decide".)

| ID | Assumption | Taken on | Why |
|---|---|---|---|
| A1 | Size = Full, although the agent is internal. Payment controls are audited, so it is treated like "regulated". | 2026-12-14 | Persona chose Full; skill defines Full only as "customer-facing or regulated" |
| A2 | File names use the order number plus the state.md name and `.md` (e.g. `00 Progress.md`); numbers follow the order of the table in `references/state.md`, not step numbers. | 2026-12-14 | Persona said "you decide" on naming |
| A3 | Improvement-round budget: at most 8 rounds, 2 weeks, EUR 300 model spend (simulated). End rule: stop when two rounds in a row gain less than 1 point on every case type, or the budget runs out. | 2027-01-18 | Persona said "you decide" (Step 08) |
| A4 | Shadow mode: 2 weeks of live cases, experts grade a stratified sample of 200 (their 8 h/week cannot grade all ~800). | 2027-02-05 | Persona said "you decide" (Step 10) |
| A5 | IDs added where templates have none: Q (open question), B (blocker), A (assumption), HC (human checkpoint), AR (access right), BM (business metric), RUN (eval run). Rounds are written "Round n" to avoid clashing with requirement IDs R1… | 2026-12-15 | Needed for cross-references; not in skill |
| A6 | AC5 target (email drafts) = 90 % on the rubric; the target itself is owned by `06 Acceptance criteria.md` AC5 | 2027-01-07 | Persona said "you decide" (Step 05) |
| A7 | One agent, no specialist roles (reason owned by `04 Architecture.md` Roles) | 2026-12-29 | Persona said "you decide" (Step 03) |
