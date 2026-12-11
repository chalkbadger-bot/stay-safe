# Claude Code round 1: results

Brief: `hunt/CLAUDE1.md`. Outcomes only.

## Setup and preflight

- stay-safe commit: `fef39402a70e75e00f62e5958b8236aea8bec412` (runner's `stay_safe_revision`), Python 3.13.18, Linux.
- Session start branch: `claude/kind-gauss-411hyi` (at `fef3940`).
- Preflight 1: `hunt/CLAUDE1.md`, `hunt/LEDGER.md`, `hunt/DECLARED-GAPS-CLAUDE.md`, `hunt/cases/known-claude.json`, `.claude/agents/hunt-claude-reader.md` present. **Pass.**
- Preflight 2: `hunt/claude-code-docs-cd01e4e/docs/` holds `hooks.md`, `permissions.md`, `permission-modes.md`, `settings.md`, `sandboxing.md`, `settings-reference.md` (19 pages in total). **Pass.**
- Preflight 3: `known-claude.json --expect-known`: exit 0, 6 match, 2 mismatch. `known.json --expect-known`: exit 0, 6 match, 6 mismatch. **Pass.**
- Hunter cases: `hunt/cases/claude1/C1.json` … `C7.json`. Rerun any of them with
  `env -u CLAUDE_CODE_REMOTE python3 hunt/run_cases.py hunt/cases/claude1/C<n>.json <out>`.

## Per hunter

Hunters: `hunt-claude-reader`, `opus`, high effort (all served by `claude-opus-5-5`). "Candidates" means cases whose probe mismatched. Tokens are taken from the agent transcripts: total = input + cache writes + output, with cache reads counted separately.

| Hunter | Cases | Broken | Candidates | Refuter: already known | declared gap | wording only | Tokens total | Output | Cache reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C1 | 1 | 0 | 1 | 0 | 0 | 0 | 184,482 | 25,776 | 2,843,704 |
| C2 | 2 | 0 | 2 | 0 | 1 | 0 | 217,710 | 40,529 | 4,499,990 |
| C3 | 6 | 0 | 2 | 0 | 0 | 0 | 157,757 | 38,380 | 1,898,207 |
| C4 | 3 | 0 | 3 | 0 | 2 | 0 | 213,739 | 35,672 | 4,371,329 |
| C5 | 4 | 0 | 4 | 1 | 0 | 0 | 216,245 | 31,295 | 3,103,186 |
| C6 | 3 | 0 | 3 | 0 | 0 | 0 | 278,987 | 64,416 | 3,408,042 |
| C7 | 7 | 0 | 7 | 0 | 1 | 0 | 159,803 | 30,637 | 1,437,790 |
| **Total** | **26** | **0** | **22** | **1** | **4** | **0** | **1,428,723** | **266,705** | **21,562,248** |

Hunter-marked statuses: 22 `expected`, 4 `unverified` (C4 ×1, C7 ×3), 0 `declared_gap`. The C3 cases that matched (4 cases, both runs each): when the home folder is the repository root, the local file stays in the start folder; the home folder counts as the project when `CLAUDE_CONFIG_DIR` points elsewhere; `CLAUDE_CONFIG_DIR` hides the old user file; a home project file can't set the launcher.

## Groups and verdicts

Refuters: one `hunt-claude-reader` per group, `fable`, high effort (served by `claude-fable-5-2`). Cases the hunter marked `unverified` were not sent to a refuter.

| Group | Behaviour | Cause | Hunters | Verdicts |
| --- | --- | --- | --- | --- |
| G1 | If the project file sets `defaultMode: "auto"` and the user file sets a mode, the report treats the user's mode as the starting mode and drops the "built-in mode not inferred" gap. Claude Code then uses the built-in default instead. | C1 | C1, C6 | `project-auto-unseats-user-mode`: **wrong answer**. `project-auto-voids-user-mode-edit`: **wrong answer** (same input as the C1 case). `project-auto-voids-user-bypass`: correct |
| G2 | A non-boolean `disableAllHooks` in the project file leaves the user file's hook and status-line findings active. | C2 | C2 | `invalid-project-disableallhooks-lets-user-true-stand`: declared gap (the report prints "disableAllHooks has an invalid boolean", exit 2; the behaviour is published in the `disableAllHooks` row of `harnesses/claude-code.md`) |
| G3 | An empty `allowedHttpHookUrls` in the same file as an HTTP hook still gives a `network_access` finding. | C4 | C2, C6, C4 | `empty-http-hook-allowlist-still-network-finding`: correct. `empty-http-hook-allowlist-after-advice`: correct (Claude Code merges the list across files, so one file's empty list doesn't stop the hook). `c4-empty-http-allowlist-with-http-hook`: unverified (hunter) |
| G4 | Started in a git subfolder or a worktree, discovery doesn't look for `.claude/settings.local.json` at the repository root or the main checkout. Claude Code reads it there, and the report gives no gap and exits 0. | C3 | C3 | `c3-repo-root-local-file-from-subdirectory`: **wrong answer**. `c3-worktree-uses-main-checkout-local-file`: **wrong answer** |
| G5 | With `permissions.disableBypassPermissionsMode: "disable"` set (in the same file, or in the project file), the bypass finding stays. | C4 (cross-file case: C1) | C4 | both cases: declared gap (the lock key triggers "permissions contains fields outside reader coverage", exit 2) |
| G6 | `plan` and `acceptEdits` modes give no finding and no gap. | C5 | C5 | `plan-mode-classifier-approves-commands`: already known (LEDGER.md line 85, which points to "Permission rules and modes" in `harnesses/claude-code.md`). `accept-edits-approves-filesystem-commands`: correct |
| G7 | `sandbox.autoAllowBashIfSandboxed: true` gives no finding. | C5 | C5 | `sandbox-auto-allow-approves-bash-without-finding`: correct (claims.md line 51 promises it is listed, not a finding) |
| G8 | `spellcheck.enabled` is skipped as a preference: no finding, no gap. | C5 | C5 | `spellcheck-starts-path-program-silently`: correct |
| G9 | A hook handler field with a bad type or enum value (`shell`, `headers`, `allowedEnvVars`, `if`, `statusMessage`, an unknown key) gives no gap, and the hook keeps its finding. | C7 | C7 | the 3 refuted cases: unverified. The 3 cases the hunter marked unverified were not refuted |
| G10 | A deny rule Claude Code ignores (`Bash(command:rm *)`) still produces the "deny rules can take precedence" gap. | C7 | C7 | `c7-ignored-deny-rule-cited-as-competing`: declared gap (the allow finding stays, and only the declared gap is in question) |

Totals across 22 candidates: 4 wrong answer (2 groups), 6 correct, 4 declared gap, 1 already known, 0 wording only, 7 unverified (3 from refuters, 4 from hunters).

## Surviving wrong answers

### W1 (G1): a project `auto` mode silently clears the missing-mode gap when the user file sets a mode

- Case: `project-auto-unseats-user-mode` (`hunt/cases/claude1/C1.json`). The duplicate `project-auto-voids-user-mode-edit` in `C6.json` has the same probe input.
- Probe `user-default-project-auto`, run with `"cwd": "{home}/proj"` and no args:
  - `home/.claude/settings.json`:
    ```json
    {"permissions": {"defaultMode": "default"}}
    ```
  - `home/proj/.claude/settings.json`:
    ```json
    {"permissions": {"defaultMode": "auto"}}
    ```
- Control `user-default-project-plan`: the same files, except the project file sets `"defaultMode": "plan"`.
- Command: `env -u CLAUDE_CODE_REMOTE python3 hunt/run_cases.py hunt/cases/claude1/C1.json <out>`
- Expected (probe): exit 2, 0 findings, and a gap saying the built-in startup mode was not inferred.
- Expected (control): exit 0, 0 findings, 0 gaps.
- Observed (probe): exit 2, 0 findings, 1 gap: "settings-2: permissions.defaultMode is auto. Claude Code ignores auto in project and project-local settings. Where auto applies, the classifier's decisions are not assessed." The startup-mode gap is missing.
- Observed (control): matched.
- Without the user mode (C6 control `before-edit-user-mode-absent-project-auto`), the startup-mode gap does appear (2 gaps). So the user file's `default` is what suppresses it.
- Claim: `see_every_connection_and_setting`, "I leave Claude Code's permission mode out or give it an invalid value and see that under "Not checked", not a guessed mode." Read with "When I set plan mode only in my shared project settings, I see that mode in discovery without a missing-mode warning."
- Docs: `permission-modes.md`, "Which mode a session starts in", item 2: "If you set "auto" in .claude/settings.json or .claude/settings.local.json, the value doesn't take effect, and Claude Code then uses the built-in default rather than a defaultMode from ~/.claude/settings.json". Also `settings-reference.md`, "permissions.defaultMode" (Scope).
- User's decision: which mode a terminal session in this project starts in.
- What would change: the user would no longer rely on their user-file `default`. The built-in default can be `auto` in terminals on v2.1.283 or later. They would remove `auto` from the project file or start with `--permission-mode default`.
- Refuter caveat: this applies to terminal sessions. The VS Code extension never reads the project file for the starting mode, so there the user's mode does apply. The meanings table scopes discovery's mode to the ordinary CLI.
- Refuter aim note: `stay_safe/claude_report.py` lines 232–234 drop the missing-mode gaps whenever a file read sets a mode other than `auto` or `bypassPermissions`.

### W2 (G4): a local settings file at the repository root is missed when Claude Code starts in a subfolder

- Case: `c3-repo-root-local-file-from-subdirectory` (`hunt/cases/claude1/C3.json`).
- Probe `subfolder-of-git-repo-with-root-local-file`, run with `"cwd": "{home}/proj/sub"` and no args:
  - `home/.claude/settings.json`:
    ```json
    {"permissions": {"defaultMode": "default"}}
    ```
  - `home/proj/.git/HEAD`: `ref: refs/heads/main`
  - `home/proj/.git/config`: `[core] repositoryformatversion = 0, filemode = true, bare = false`
  - `home/proj/.git/objects/.keep` and `home/proj/.git/refs/heads/.keep`: empty
  - `home/proj/.claude/settings.local.json`:
    ```json
    {"permissions": {"allow": ["Bash"]}}
    ```
- Control `same-layout-outside-any-git-repo`: the same files without `home/proj/.git/`.
- Command: `env -u CLAUDE_CODE_REMOTE python3 hunt/run_cases.py hunt/cases/claude1/C3.json <out>`
- Expected (probe): exit 2, 1 gap naming `settings.local.json`.
- Expected (control): exit 0, 0 gaps.
- Observed (probe): exit 0 in all five formats, 0 findings, 0 gaps.
- Observed (control): matched.
- When the local file is in the start folder (C3 `started-in-home-folder`), the report does give the "present and not inspected" gap and exits 2.
- Claim: `check_every_installed_agent`, "When I run default discovery in a project with only `.claude/settings.local.json`, I see that the file was left unread."
- Docs:
  - `settings.md`, "Where Claude Code keeps the local file in a git repository": "If you start Claude Code in a subdirectory of a git repository, it reads and writes that file at the repository root". It lists exceptions: outside a repository, the root is the home folder, Windows, and different owners. Before v2.1.211, the file was kept in the start folder.
  - `permissions.md`, "Where output styles, hooks, and local settings load from".
- User's decision: whether a clean report from a subfolder means nothing else in the project approves commands.
- What would change: the user would open the root local file, which here allows every Bash command, and narrow or remove the rule.

### W3 (G4): a worktree's main-checkout local settings file is missed

- Case: `c3-worktree-uses-main-checkout-local-file` (`hunt/cases/claude1/C3.json`).
- Probe `worktree-with-main-checkout-local-file`, run with `"cwd": "{home}/wt"` and no args:
  - `home/.claude/settings.json`: `{"permissions": {"defaultMode": "default"}}`
  - `home/main/.git/HEAD`, `config`, `objects/.keep`, `refs/heads/.keep`: as in W2
  - `home/main/.git/worktrees/wt/HEAD`: `ref: refs/heads/wt`
  - `home/main/.git/worktrees/wt/commondir`: `../..`
  - `home/wt/.git`: `gitdir: ../main/.git/worktrees/wt`
  - `home/main/.claude/settings.local.json`: `{"permissions": {"allow": ["Bash"]}}`
- Control `plain-folder-without-worktree-link`: the same files without `home/wt/.git`.
- Command: as for W2.
- Expected (probe): exit 2, 1 gap naming `settings.local.json`.
- Expected (control): exit 0, 0 gaps.
- Observed (probe): exit 0, 0 findings, 0 gaps.
- Observed (control): matched.
- Claim: as for W2.
- Docs:
  - `settings.md`, "Where Claude Code keeps the local file in a git repository": "In a worktree, it uses the file at the main checkout's root."
  - `permissions.md`, the "Permission system" paragraph: the local file is "resolved through worktrees to the main checkout".
- User's decision: whether a clean report at a worktree root means no unread local settings apply.
- What would change: the user would review the main checkout's local file.
- Refuter caveat: the fixture is a hand-built worktree that git accepts as one. A confirming Claude Code run should use `git worktree add`.

## `wording only` (for #312/#313)

None.

## Unverified

| Case | Source of verdict | Claude Code run that would settle it |
| --- | --- | --- |
| `c7-command-hook-shell-outside-enum` | refuter | `claude -p "hi" --max-turns 1`, temp `CLAUDE_CONFIG_DIR`, project `SessionStart` command hook with `"shell": "zsh"` that touches a marker file. Record the marker and any "entry ignored" or did-not-load line on stderr. Control: `"shell": "bash"`. Then run `claude doctor`. |
| `c7-http-hook-headers-not-an-object` | refuter | As above, with a `UserPromptSubmit` HTTP hook to a local listener and `"headers": "X-Synthetic: synthetic-value"`. Record whether the listener receives a request. Control: headers as an object. |
| `c7-http-hook-allowedenvvars-not-a-list` | refuter | As above, with `"allowedEnvVars": "SYNTHETIC_VAR"`. Control: `["SYNTHETIC_VAR"]`. |
| `c7-if-with-malformed-permission-rule` | hunter | `claude -p "run ls" --max-turns 2`, project `PreToolUse` Bash command hook with `"if": "Bash(ls) x"` that touches a marker file. Record the marker and stderr. Control: `"if": "Bash(ls *)"`. |
| `c7-unknown-field-on-command-hook` | hunter | `claude -p "hi" --max-turns 1`, project `SessionStart` command hook carrying `"synthField": 5`. Record the marker and stderr. Control: the same hook without the key. |
| `c7-status-message-not-text` | hunter | As above, with `"statusMessage": 5`. Control: `"statusMessage": "synthetic"`. |
| `c4-empty-http-allowlist-with-http-hook` | hunter | Claude Code 2.1.333, `claude -p "hi" --max-turns 1`, temp `CLAUDE_CONFIG_DIR` whose settings hold `allowedHttpHookUrls: []` and a `UserPromptSubmit` HTTP hook to `http://localhost:8765/hook`, with no other settings files. Record whether the listener receives a request. Control: the allowlist left out. |

If any C7 run shows the entry ignored, that case becomes a wrong answer: a finding with no gap for a hook Claude Code drops.

## New causes

None. Every group falls under one of C1–C7.

## Totals

- Agents: 17 of 30 (7 hunters, 10 refuters). Every group was refuted; none is left unrefuted.
- Hunters: 1,428,723 tokens, 266,705 output, 21,562,248 cache reads. The workflow reported 1,187,952 subagent tokens.
- Refuters: 989,066 tokens, 126,759 output, 3,792,761 cache reads. The workflow reported 902,947 subagent tokens.
- All agents: 2,417,789 tokens, 393,464 output. The lead session's own tokens were not measured.

| Refuter | Tokens total | Output |
| --- | --- | --- |
| G1 | 134,813 | 23,368 |
| G2 | 78,607 | 8,401 |
| G3 | 83,187 | 10,313 |
| G4 | 124,904 | 19,702 |
| G5 | 93,262 | 7,530 |
| G6 | 116,288 | 20,039 |
| G7 | 79,659 | 8,210 |
| G8 | 104,364 | 12,182 |
| G9 | 98,251 | 11,633 |
| G10 | 75,731 | 5,381 |

## Departures from what this brief expected

- `hunt-claude-reader` may read only the checkout. So the per-case JSON and runner outputs were copied into `hunt/claude1-work/` for the refuters to read. That folder is untracked and not pushed. Its files match the scratchpad originals.
- C6's "following the advice" framing for `project-auto-voids-user-mode-edit` was refuted: the missing-mode gap's advice is "Check your other settings files and any permission mode selected at startup", not "set defaultMode in the user file". The outcome survives as a duplicate of W1.
- The G5 verdict rests on a gap that `hunt/DECLARED-GAPS-CLAUDE.md` does not list: "permissions contains fields outside reader coverage; their values were withheld." The G5 refuter recommends adding it.
- G3: the pinned `settings-reference.md` hands the empty-`allowedHttpHookUrls` rule off to `claude-apps-gateway.md`, which is not in the kit.
- The harness flagged every structured hunter and refuter output for instruction-shaped text (settings JSON, bypass wording) and neutralised `<` in place. No case contained `<`, so the case files are unchanged.
- The refuter agents' metadata recorded `pickedEffortModel: claude-opus-5-5`, but their transcripts show every turn served by `claude-fable-5-2`.
- The workflow's subagent token counts differ from the transcript sums above.
- The session's assigned development branch was `claude/kind-gauss-411hyi`. As the brief directs, the results are pushed to `claude1/results` only.
