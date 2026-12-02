# Hunt root causes (Codex and Claude Code)

All bug candidates below were filed upstream by the owner on 2026-12-02. Their probe cases are in `hunt/cases/regression.json`.

## Codex

stay-safe `68c6a8f` (identical `stay_safe/` at fork `4d6f6f8`); Codex pinned at `3d86e43` (0.172.0).

Each cause is a pattern in how the reader models Codex. Instances were bug candidates and are now filed.

| # | Root cause | Instances | Status | Direction of error |
| --- | --- | --- | --- | --- |
| RC1 | Codex rejects the file; the report is silent | #254 family (#182, #183, #186, #251, nine variants on #254). New from the list check: `cwd`/`args`/`env`/`env_vars` on an HTTP MCP server; `startup_timeout_sec = -1`; `approval_policy = "untrusted"` (gap says "unhandled", not "won't load") | reported; new variants posted on #254 | missed load failure |
| RC2 | A saved approval matches the program at any path | #252 | reported | understated scope |
| RC3 | Settings are read one at a time; same-file interactions Codex applies are not modelled | W1 sandbox text under full access; W6 `cached` search goes live under full access; W3 disabled `codex_apps` turns Apps off | filed | wrong text / over- and under-statement |
| RC4 | Layer rules are incomplete: what Codex reads, or strips, depends on which layer a file is | W8 project files strip `profile`; project files strip `notify`, `model_providers`, `otel`; W7 user layer also reads `~/.agents/skills` | filed | **hidden finding (W8)**, over-warning (project keys), missing gap (W7) |
| RC5 | Fields accepted as known with no meaning modelled, so they get neither the unknown-field gap nor an evaluation | W5 `environment_id`; W4 reserved server name `codex_apps`; G11 `omit_tools_from` (unverified) | filed | wrong claim, clean exit |
| RC6 | Advice is keyed to the configured value, not to what Codex does when the value is absent | W2 `never` with no `sandbox_mode` suggests `workspace-write`; missing `approval_policy` step suggests `on-request` (looser in a project marked untrusted) | filed | advice loosens the sandbox or approval |

## List check (after round 1)

Each cause's finite list was checked against the pinned source; about 184K agent tokens.

- **RC4, project-file key list** (12 keys, `config/src/loader/mod.rs:92-105`): the reader evaluates `notify` (finding), `model_providers` (listed) and `otel.headers_helper` and `gateway_oauth.credential_export` (gaps) in a project file. Codex removes all of them. Drafted in `project-keys-issue.md`.
- **RC3, no-sandbox branches:** no new instance. The network-left-open omission was judged correct in round 1 (G12).
- **RC5, MCP fields without a meanings row** (9 besides `environment_id`): no field changes a statement about a server Codex loads. Two load failures fall under RC1. Unsettled in the pinned tree: whether tools hidden by `omit_tools_from` can still be called, how a relative `cwd` is resolved, and whether `tool_input_schema_max_bytes = 0` is rejected.
- **RC6, advice for missing settings:** `SANDBOX[None]` and `FULL_ACCESS_TOOLS[None]` cover the case where no other file sets read-only, not a missing setting, and both tighten. The missing-`approval_policy` step is a new instance, added to the W2 draft.

After the list check, reading found only RC1 variants. Remaining questions need live Codex runs.

## Severity

- **Moderate:** W8 (a repository hides its own write grant from the trust decision) and W2 (following the advice can widen write access).
- **Low to moderate:** W6 and W7.
- **Low:** W1, W3/W4 (over-warning), W5, the project-file keys (over-warning) and the missing-`approval_policy` advice (untrusted projects only).
- **None found:** no missed live risk from the reader's own settings, and no leaked private value (R4 clean).

## Open

- Unverified, needing a Codex run: G01 (×3), G11 `omit_tools_from`, G15 (×3).
- Unsettled by source: `omit_tools_from` callability, relative MCP `cwd`, `tool_input_schema_max_bytes = 0`.
- Finding for Codex is complete: the list check found no new cause.

## Claude Code

stay-safe `68c6a8f`; Claude Code docs pinned at `cd01e4e`. Round `hunt/CLAUDE1.md` (results on `claude1/results`), then a list check and a private-values check in the lead session.

| # | Root cause | Instances | Status | Direction of error |
| --- | --- | --- | --- | --- |
| RC-C1 | Discovery finds the local settings file only in the start folder; Claude Code resolves it to the repository root (subfolder) or the main checkout (worktree) | W2 subfolder, W3 worktree | filed (one issue) | missed gap; clean report, exit 0 |
| RC-C2 | Mode resolution ignores per-file exceptions: a project `auto` stops a user-file mode from applying | W1 | filed | missing gap |

Both are the same kind of cause as Codex RC4: the reader doesn't apply which file the agent reads, or what it honours in each file.

### List check (Claude Code)

- **Files located by a rule other than the start folder:** only W2 and W3. Home-root and no-repository exceptions, an older start-folder local file and the shared settings file are handled correctly. `.mcp.json`, managed settings and `/cd` are declared out of scope.
- **Values ignored by file:** only W1. Project `bypassPermissions` carries a version caveat in its finding (correct by design). `statusLine` narrowed by a user `disableAllHooks` gives a gap (correct). Other per-file keys aren't evaluated by the reader.

### Private values (Claude Code)

72 planted values across hooks, permission rules, command and helper settings, SSH entries, `env`, unknown fields, malformed values, paths, discovery, cloud mode and invalid JSON: none appeared in any format. Cases: `hunt/cases/privacy-claude.json`.

### Open (Claude Code)

- Seven unverified cases need live Claude Code runs (commands in `hunt/claude1-results.md` on `claude1/results`). Six are hook handler fields with bad values; if Claude Code drops those hooks, each is a finding for a hook that never runs.
