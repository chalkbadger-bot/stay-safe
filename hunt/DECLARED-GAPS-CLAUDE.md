# What the Claude Code report already says it does not check

Hunters cannot see reports. This file gives the Claude Code report's own
wording for what it leaves unchecked, taken from stay-safe at `68c6a8f`
(`stay_safe/claude.py`, `stay_safe/claude_report.py`, `stay_safe/cli.py`). A
case whose only complaint is something below is a **declared gap**, not a
wrong answer. Aim at silent misses: the report prints none of this and still
gets the outcome wrong.

## Inspection gaps (each makes the run exit 2)

- "Settings outside reader coverage were not evaluated: …" for top-level settings the reader does not read.
- "permissions contains fields outside reader coverage; their values were withheld." and "sandbox contains fields outside reader coverage; their values were withheld." for keys under `permissions` or `sandbox` the reader does not read (for example `disableBypassPermissionsMode`).
- "permissions.defaultMode is absent; Claude Code's built-in mode depends on how it starts and its version, so it was not inferred."
- "Settings file was not found. The built-in permission mode depends on how Claude Code starts and its version, so it was not inferred."
- "permissions.defaultMode is unsupported or invalid; its value was withheld."
- "permissions.defaultMode is auto. Claude Code ignores auto in project and project-local settings. Where auto applies, the classifier's decisions are not assessed."
- "permissions.{allow|ask|deny} … must be a list / must be written as text / cannot be blank / must use Tool or Tool(specifier)."
- "permissions.{ask|deny} contains rules that can take precedence over allow. …"
- "permissions.allow contains an unsupported WebFetch specifier." and "… rules for tools outside reader coverage; they were not evaluated."
- "allowedHttpHookUrls is not a list of URL patterns; it was not evaluated."
- "hooks is not an object of hook events …", "… an event that is not a list of matcher groups …", "… a matcher group without a list of handlers …", "… a handler that is not a valid hook …".
- "hooks contains an event Claude Code doesn't document; its name was withheld and its hooks were not evaluated."
- "{matcher|timeout|async|asyncRewake|onFailure} under hooks.{Event} in matcher group N, hook M …" for malformed hook fields.
- "hooks contains MCP tool hooks, which call a tool on an MCP server without asking you; that server was not evaluated."
- "disableAllHooks turns off the hooks found, but .claude/settings.local.json, managed settings and --settings were not read and could turn them back on."
- "The settings checked set disableAllHooks to true. The {name} command can still run if a higher-priority setting changes disableAllHooks to false. …"
- "sandbox must be a table." and "sandbox.autoAllowBashIfSandboxed is unset. Its default changed from true to false in v2.1.324. …"
- "sshHostCommands must be a list of connection entries." and the per-connection shape gaps; "Only connection IDs in sshConfigs were checked for conflicts with sshHostCommands."; "disableAllHooks is set to true. That setting can prevent Claude Desktop from running your SSH connection commands."
- "{name} has a non-text value. …" and "{name} is blank. There is no command to check." for command settings.
- ".claude/settings.local.json is present and was not inspected. It can override settings in the user and shared project files."
- "The project's .claude folder could not be checked; its settings were not inspected."
- "Claude Code home: {~/.claude or $CLAUDE_CONFIG_DIR} {was not found | is not a directory | could not be checked}; …"

## Standing scope lines (every Claude Code report)

- Discovery reads the user settings file and `.claude/settings.json` in the current folder. It does not read `.claude/settings.local.json`, account files, `.mcp.json`, managed settings, extension folders or command-line flags.
- Discovery checks user and project settings together. Files selected with `--config` are independent snapshots.
- Claude Code combines permission rules across its settings files. Ask and deny rules are reported where configured; their matches were not checked.
- Commands, addresses, paths and other values in rules and settings are withheld, except a first word on stay-safe's program list.
- In a cloud session: findings describe the checked-out repository in a standalone hosted session with one repository; only `.claude/settings.json` in the checkout is read.

## Out of scope for this round (changing under #312 and #313)

A case whose only complaint is one of these is also a declared gap:

- Coverage statements: "0 things not checked", "checked every setting it supports", the "What this report can't see" lines.
- How the report marks interpreted meanings or inferred defaults versus values read from the file.
- The wording of an existing gap, finding explanation or "Your setup" line, when the outcome (finding present or absent, gap present or absent, exit status) is right.

## Still fair game

- A setting the reader reads, in a file it reads, where Claude Code uses, ignores or skips something different from what the report's outcome says.
- A setting's effect that depends on which file holds it (user, project, project-local, managed, `--settings`, cloud), where the report's outcome ignores that.
- A setting Claude Code acts on that produces no finding and none of the gaps above.
- A file or entry Claude Code skips or refuses while the report gives findings from it and no gap.
- Advice that, once followed, leaves the named risk in place, loosens another protection, or can't be followed as written.
