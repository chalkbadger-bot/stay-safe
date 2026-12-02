# Ledger: what the hunt already knows

Read this before writing or judging any case. A case that shows a behaviour
listed here is **already known**: hunters do not return it, and refuters give
it the verdict `already known` with the ledger line it matches.

Entries describe behaviours, not single inputs. If your case is another input
that shows the same behaviour, it is covered.

## Known wrong answers (reported upstream, not yet fixed)

- **Codex rejects the file, the report is silent.** A value of the wrong type,
  a value outside an enum, or a pair of settings Codex refuses together, inside
  a table the reader reads (`apps`, `mcp_servers`, `sandbox_workspace_write`,
  `model_providers`). The report lists the entry as configured, prints no gap
  and exits 0. This covers every field in those four tables, including
  transport fields on the wrong kind of MCP server, oauth and helper pairs,
  `env_vars` sources, reviewer values, provider conflicts, reserved provider
  ids and `wire_api`. (chalkbadger/stay-safe#254, #182, #183, #186, #251)
- **A saved approval also matches the program at any absolute path.** The
  finding and its advice describe the pattern as the words a command must
  start with. (#252)

## Declared gaps (the report says it did not check; not wrong answers)

Everything in `hunt/DECLARED-GAPS.md`, and specifically:

- A legacy `features.connectors` alias changing whether Apps are on.
- Filter, `exclude`, `include_only` and `set` fields under `shell_environment_policy`.
- Any rules-file line that is not a one-line
  `prefix_rule(pattern=[…], decision="allow")`: multi-line rules, omitted
  decision, nested or alternative patterns, other keyword order, `match` and
  `not_match`, `host_executable`, prompt and forbidden rules. (#301 asks for
  more coverage here; it is a coverage request.)
- Codex's own migration removing saved records with banned prefixes.
- Profiles, plugins, trusted projects, managed requirements and command-line
  overrides.

## Judged correct (do not re-argue)

- Which saved approvals get the "broad" label: a two-word interpreter record is
  not called broad, and a pattern written as one string containing a space is.
- A provider field the reader does not read producing no finding by itself.

## Unverified (needs a Codex run, not more reading)

- A lone carriage return inside a rules-file comment hiding an allow record.

## Areas with little left

Two rounds covered these; do not start new cases in them unless the round's
brief says so:

- Settings and combinations Codex rejects.
- Saved approvals.

## Not yet hunted

- Whether each risk's conditions are right: approval policy with sandbox mode,
  tool approval inherited from defaults, hooks and notify programs.
- Settings that start a program or open a connection and that the reader
  neither reports nor lists as unchecked.
- Planted private values in every output format.
- The workspace and profile claims.
- Following the advice, with the declared gaps in hand.

# Claude Code

Read this section for the Claude Code round. Nothing above applies to Claude
Code except the general rules on entries describing behaviours.

## Known wrong answers or differences (published, not yet fixed)

From `harnesses/claude-code.md` "What changed" (docs `161fdcb` to `cd01e4e`):

- **Hooks on `SubagentStart` and `SubagentStop` for the built-in `web-fetch`
  agent.** Claude Code runs them only from managed settings; a hook in user
  settings gets a program finding. (smoke test `known-web-fetch-subagent-hooks`)
- **A broken settings file in a `-p` run.** A field error such as a string
  `cleanupPeriodDays` can make Claude Code skip the whole file; the report
  gives findings from it with no gap. (smoke test
  `known-broken-file-in-print-run`) Other field errors that skip the file are
  the same behaviour.
- **`PreSkillShellCommand`** and its handler types, as listed there.
- The five "Other changes affecting the interpretation of a report" listed there.

Add newer Claude Code issues from the upstream tracker here before the round
(the cloud session cannot read the tracker).

## Fixed (regression only)

- Malformed hook fields (`timeout`, `async`, `asyncRewake`, `onFailure`,
  `matcher`) are named as gaps (#263). Hook decision effects (#292).

## Declared gaps

Everything in `hunt/DECLARED-GAPS-CLAUDE.md`, including its section on
wording that #312 and #313 will change.

## Not yet hunted

All of the Claude Code report.
