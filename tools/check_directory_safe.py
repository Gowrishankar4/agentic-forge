#!/usr/bin/env python3
"""Pre-check the plugin folder for text the Claude directory's automatic check refuses.

Lessons from earlier submissions: when any text in a plugin changes, the check flags every
file that holds a code block, install or download wording, package manager names, settings
or credential file names, variables such as $TOKEN, web addresses, hook names, agent file
names, Claude Code options, steps that start another agent, ${...} options or character
codes. Keeping the plugin folder free of all of these lets updates pass without review.

Usage:  python3 tools/check_directory_safe.py [plugin_dir]
Exit code 1 when anything is found.
"""
import pathlib
import re
import sys

PLUGIN = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "plugins/agentic-forge")

RULES = [
    ("code block (fence)", re.compile(r"^\s*(```|~~~)", re.M)),
    ("code block (indented)", None),  # handled below
    ("install / download wording", re.compile(r"\b(install\w*|download\w*|uninstall\w*)\b", re.I)),
    ("package manager", re.compile(r"\b(npm|npx|pnpm|yarn|pip3?|pipx|brew|apt(-get)?|cargo|gem|curl|wget|uvx?)\b", re.I)),
    ("settings / credential file", re.compile(r"(\.env\b|settings(\.local)?\.json|credentials?\b|\.npmrc|\.netrc|id_rsa|api[_ -]?key)", re.I)),
    ("variable like $TOKEN", re.compile(r"\$\{?[A-Za-z_][A-Za-z0-9_]*")),
    ("web address", re.compile(r"(https?://|www\.|\b[a-z0-9-]+\.(com|org|net|io|ai|dev|app|co|in)\b)", re.I)),
    ("bare file name that reads as an address", re.compile(r"(?<![/\w.-])[A-Za-z0-9_-]+\.(md|json|yml|yaml|py|sh|txt)\b")),
    ("hook name", re.compile(r"\b(SessionStart|SessionEnd|PreToolUse|PostToolUse|UserPromptSubmit|Stop|SubagentStop|PreCompact|Notification)\b")),
    ("hook wording", re.compile(r"\bhooks?\b", re.I)),
    ("agent file name", re.compile(r"\b(CLAUDE|AGENTS|GEMINI)\.md\b")),
    ("Claude Code option", re.compile(r"(?<![\w-])--[a-z][a-z-]+")),
    ("starting another agent", re.compile(r"\b(sub-?agents?|spawn\w*|launch\w* (an? )?agent|task tool|start (an?|another) agent)\b", re.I)),
    ("${user_config} option", re.compile(r"\$\{")),
    ("character code", re.compile(r"&#?\w+;")),
    ("script wording", re.compile(r"\b(scripts?|shell|bash|powershell|terminal command)\b", re.I)),
    ("token / secret value wording", re.compile(r"\btokens?\b", re.I)),
    ("odd link", re.compile(r"\]\([^)]*\s[^)]*\)")),
    ("Dockerfile or shell keyword in capitals", re.compile(r"\b(RUN|CMD|ENTRYPOINT|EXPORT|SET|ECHO|COPY|ADD|ENV|ARG)\b")),
    ("capitals placeholder (reads as a variable)", re.compile(r"\b[A-Z]+[-_][A-Z][A-Z_-]*\b")),
    ("short shell command in capitals", re.compile(r"\b(TR|LS|CD|CP|MV|RM|PS|DF|DU|TOP|Top|CAT|TEE|SED|AWK|DD|NC|SSH)\b")),
    ("percent sign (reads as a %VARIABLE%)", re.compile(r"%")),
    ("shell builtin word", re.compile(r"\b(eval\w*|exec\w*|history|git|sources?|sudo|chmod|chown|alias|xargs|nohup|crontab|systemctl|rm -|mkdir)\b", re.I)),
]

TEXT_EXT = {".md", ".json", ".yml", ".yaml", ".txt"}
LISTING_KEYS = ("email", "homepage", "repository", "documentationUrl", "supportUrl", "privacyPolicyUrl", "termsOfServiceUrl")


def check_file(path: pathlib.Path):
    text = path.read_text(encoding="utf-8")
    findings = []
    lines = text.splitlines()
    for lineno, line in enumerate(lines, 1):
        stripped = line.strip()
        # plugin.json listing fields are read only by the directory; their URLs are allowed.
        if path.name == "plugin.json" and any(f'"{k}"' in line for k in LISTING_KEYS):
            continue
        for name, rx in RULES:
            if rx is None:
                continue
            if rx.search(line):
                findings.append((lineno, name, stripped[:90]))
        # indented code (markdown only): 4+ spaces (or a tab) not inside a list continuation
        if path.suffix == ".md" and re.match(r"^( {4,}|\t)\S", line) and not re.match(r"^\s*([-*+]|\d+\.)\s", line):
            prev = lines[lineno - 2].strip() if lineno > 1 else ""
            if prev == "" or not re.match(r"^([-*+]|\d+\.)\s", prev):
                findings.append((lineno, "code block (indented)", stripped[:90]))
    return findings


def main():
    total = 0
    for path in sorted(PLUGIN.rglob("*")):
        if path.is_file() and path.suffix in TEXT_EXT:
            for lineno, name, snippet in check_file(path):
                total += 1
                print(f"{path}:{lineno}: {name}: {snippet}")
        elif path.is_file() and path.suffix not in TEXT_EXT and path.name != "icon.png":
            total += 1
            print(f"{path}: unexpected non-text file (only .claude-plugin/icon.png is allowed)")
    if total:
        print(f"\n{total} finding(s). Reword or move the text out of the plugin folder (the repository README is fine).")
        sys.exit(1)
    print(f"OK: {PLUGIN} is clean for the directory check.")


if __name__ == "__main__":
    main()
