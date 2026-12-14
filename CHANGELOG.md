# Changelog

## 1.0.4 — 2026-12-14

- Directory check: test runs are numbered "Test 1, Test 2 …" (no TR prefix, which reads as the tr command) and "Top" became "Main". No change in behaviour.

## 1.0.3 — 2026-12-14

- Directory check: no "git", "source" or capitals placeholders (AGENT-NAME) left in the plugin text; folders are described in plain words. No change in behaviour.
- Safety checker covers these patterns.

## 1.0.2 — 2026-12-14

- Directory check: "eval" and "history" are shell command names, so the plugin text now says tests, test runs (ID prefix TR) and record of changes; the testing guide is `references/testing.md`. No change in behaviour.
- Safety checker covers shell builtin words.

## 1.0.1 — 2026-12-14

- Directory check: the eval-run ID prefix is now EV (it was RUN), percentages are written as "percent" (paired % signs read as a variable), and the placeholder example no longer looks like a variable name. No change in behaviour.
- Safety checker covers these patterns.

## 1.0.0 — 2026-12-14

First public release.

- Quick check: "Is this agent-shaped?" — simpler-fix test, technical and business fit, readiness, route (Build, Delay, Redirect, Backlog).
- Full journey in five phases and thirteen steps with gates G1–G5 and named approvers.
- Requirement document, architecture, platform and acceptance criteria, locked at G2 with a change rule.
- Golden dataset and graders from real, redacted cases; held-out set; versioning; improvement rounds with a budget and end rule.
- Production checklist, shadow mode scorecard, go-live sign-off pack, rollout plan, runbook.
- One folder of shared state per agent with a Progress file read first every session.
- Click-to-answer questions throughout. Lite and Full sizes.
- Works alongside Agentic Prompt and Agentic Playbook when available.
