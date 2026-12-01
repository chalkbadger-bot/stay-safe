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
