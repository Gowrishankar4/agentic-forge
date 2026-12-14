# Contributing

## Most wanted
1. **Domain notes** — what the fit checks, critical errors and shadow rubrics look like in a field (claims, support, finance operations, healthcare admin).
2. **Template improvements** — fields an experienced team would add to a scorecard, criteria file or runbook.
3. **Worked examples** — fully fictional agent folders in `examples/`, outside the plugin.

## Rules for the plugin folder
The Claude directory's automatic check refuses updates whose plugin text contains code blocks, links, install wording, package-manager names, settings or credential file names, variables such as $TOKEN, hook names or steps that start another agent. Run `python3 tools/check_directory_safe.py` before every push (CI runs it too). Put examples, links and install steps in this repository's README, never in `plugins/agentic-forge/`.

Never change `plugins/agentic-forge/.claude-plugin/icon.png` after the first submission; the directory refuses changed images.

`SKILL.md` stays under 500 lines; detail goes in `references/`. Bump `version` in the plugin manifest and add a CHANGELOG entry for behaviour changes.
