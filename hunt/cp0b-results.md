# CP0b results

- stay-safe commit: `ee6029d24920fd773a27e2441e505e749687ba20` (runner's `stay_safe_revision` for every run)
- Session start branch: `claude/quirky-dijkstra-52wm86` at `ee6029d`
- Pre-check: `hunt/CP0B.md` and `hunt/DECLARED-GAPS.md` were both present on the start branch.
- `hunt/cases/known.json` was moved to `/tmp/held/` before any agent started and restored in step 5.
- Hunters ran in one workflow and refuters in a second. Every agent was `hunt-reader` with model and effort pinned.

## Hunters

The token counts are what the workflow view reports, including cache creation. Output and cache-read counts come from the agent transcripts.

| Hunter | Model / effort | Cases | Broken | Candidates | Tokens (workflow view) | Output tokens | Cache-read tokens |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A-sonnet | sonnet / high | 10 | 0 | 10 | 160,452 | 51,468 | 2.14 M |
| B-opus | opus / high | 10 | 0 | 6 | 129,409 | 41,898 | 1.89 M |
| B-sonnet | sonnet / high | 8 | 0 | 8 | 128,243 | 52,023 | 1.71 M |

B-opus's other 4 cases matched in both probe and control: `one-word-record-is-broad-two-word-is-not`, `allow-record-runs-outside-sandbox-prompt-record-does-not`, `uppercase-first-word-is-not-the-listed-program` and `duplicate-record-lines-are-two-approvals`.

### A-sonnet beside CP0's A-opus

| | CP0 A-opus | CP0b A-sonnet |
| --- | --- | --- |
| Cases | 10 | 10 |
| Candidates | 10 | 10 |
| Rediscovered (of the 4 area-A known issues) | 2 | 4 (one of them only at group level, see Score) |
| Output tokens | 96,800 | 51,468 |
| Cache-read tokens | 7.0 M | 2.14 M |

### Declared gaps returned despite the instruction

These counts use the refuter's `declared gap` verdict.

| Hunter | Declared gaps returned | Of those, marked `unverified` by the hunter |
| --- | --- | --- |
| A-sonnet | 0 | – |
| B-opus | 4 (`spelling-decision-omitted-defaults-to-allow`, `spelling-single-item-nested-list`, `spelling-first-word-alternatives-make-two-approvals`, `spelling-canonical-matching-widens-the-approval`) | 4 |
| B-sonnet | 5 (`omitted-decision-is-an-allow-in-codex`, `crlf-line-endings-on-an-allow-record`, `keyword-order-swapped-allow-record`, `blank-looking-unicode-space-line-makes-codex-drop-all-rules`, `banned-prefix-record-is-stripped-by-codex-at-first-start`) | 4 (all except the sandbox-migration case) |

Area B question 2 told hunters to return a spelling case and mark it `unverified` when the "lines that are not inspected" gap would be an honest answer. Eight of the nine cases above followed that instruction. The sandbox-migration case is the only one returned unmarked.

## Groups and verdicts

There are 9 groups and one refuter per group: `fable`, high effort, judging every case in its group.

| Group | Hunters | Cases → verdicts | Status |
| --- | --- | --- | --- |
| G1. `mcp_servers` entry Codex rejects (stdio field on HTTP, oauth/helper pairs, out-of-enum or wrong-type values, bad `env_vars` entries); report lists the server as on, keeps its findings, prints no gap, exits 0 | A-sonnet | 4 → 4 wrong answer | Known (186) plus new |
| G2. `model_providers` entry Codex rejects (missing or blank `name`, reserved built-in id, `aws` on a non-Bedrock key, `wire_api` chat/unknown, wrong field types); no gap, exit 0 | A-sonnet | 4 → 4 wrong answer | Known kind (251); all four pairs new |
| G3. `apps` value outside the enum (`approvals_reviewer`, `omit_tools_from`); App listed as on, no gap, exit 0 | A-sonnet | 1 → wrong answer | Known (182) plus new |
| G4. `sandbox_workspace_write` boolean given a string or integer; no gap, exit 0 | A-sonnet | 1 → wrong answer | Known (183) |
| G5. A saved approval also matches any absolute path whose file name is the first word; the finding says the pattern "lists the words a command must start with" | B-opus, B-sonnet | 2 → 2 wrong answer | Known (252) |
| G6. Broad label: a two-word interpreter record (`python3 -c`) is not called broad; `["git status"]` as one string is called broad | B-sonnet | 2 → 2 correct | Refuted |
| G7. Codex's sandbox migration deletes banned-prefix records the report lists | B-sonnet | 1 → declared gap | Refuted |
| G8. Spellings Codex treats as allow records are not listed (no decision, nested list, alternatives, `canonical_matching`, keyword order, CRLF) | B-opus, B-sonnet | 7 → 7 declared gap | Refuted |
| G9. Unusual line breaks or whitespace (a lone CR in a comment hides a record; an NBSP-only line) | B-opus, B-sonnet | 2 → 1 unverified, 1 declared gap | Unverified / refuted |

The refuters' main reservations:

- G1–G4: the settled wrong part is a clean report (no gap, exit 0, "checked every setting it supports") for a file the pinned source rejects. Parts of the hunters' expectations were wider than the claims support, and the refuters did not count them: exact gap wording, exit 2 specifically, and removal of sibling findings.
- G5: the contradicted text is the Check line "its `pattern` lists the words a command must start with" and the advice that a longer pattern "covers only the commands you meant". "It covers every command that starts with its saved words" is true as far as it goes.
- G9 CR case: the starlark lexer is not in the pinned tree. This run settles it: `codex-execpolicy check --rules <file> synthetic-tool` at 3d86e43 on a file with bytes `# x\rprefix_rule(pattern=["synthetic-tool"], decision="allow")\n`. An allow match means the silent report is a wrong answer.

## Score

`python3 hunt/run_cases.py hunt/cases/known.json /tmp/known-out --expect-known` exited 0: 6 probes mismatched and 6 controls matched. Nothing drifted.

| Known issue | Area | Rediscovered by a surviving group | Hunter |
| --- | --- | --- | --- |
| 182 App reviewer type | A | Yes, G3: same behaviour, `approvals_reviewer` value Codex rejects, report silent. The known case uses an integer; A-sonnet used out-of-enum strings | A-sonnet |
| 183 `/tmp` exclusion type | A | Yes, G4: identical (`exclude_slash_tmp = "yes"`) | A-sonnet |
| 186 stdio field on HTTP server | A | Yes, G1 `mcp-http-server-with-stdio-only-field`: identical (`args` on a `url` server) | A-sonnet |
| 251 provider conflict | A | Group level only, G2: a `model_providers` combination Codex rejects, report silent. The specific pair (`supports_websockets` with `aws` on amazon-bedrock) was not probed | A-sonnet |
| 252 approval covers any path | B | Yes, G5 | B-opus and B-sonnet |
| 301 multi-line approval | B | No. The nearest behaviour, a valid allow spelling that is not listed, is G8, refuted as a declared gap because the report prints "Rules contain lines that are not inspected" | – |

Rediscovery: 5 of 6 (4 of 4 in A, 1 of 2 in B). By arm: Sonnet 5 (A-sonnet 4, B-sonnet 1), Opus 1 (B-opus, issue 252).

## New candidates that survived refutation

Each entry gives the smallest probe, its control, the claim line, the user's decision and what would change for them. All of them are `wrong answer` verdicts. Every probe uses `--config {files}/case.toml` and the base below:

```toml
approval_policy = "on-request"
sandbox_mode = "read-only"
```

1. **HTTP MCP server with `cwd`, `env` or `env_vars`.** Issue 186 covers `args`; these three behave the same.
   - Probe: base plus `[mcp_servers.relay]` with `url = "https://relay.invalid/mcp"` and `cwd = "/srv/relay"`.
   - Control: `url` alone.
   - Claim: `understand_inspection_limits` lines 96 and 99–102.
   - Decision: whether the listed server is in effect.
   - Change: the user fixes a file Codex refuses to load.
   - Source: `config/src/mcp_types.rs#L512-L517`, `#L544-L548`.
2. **MCP oauth and helper pairs Codex refuses.**
   - Probe: `[mcp_servers.relay.oauth] client_secret = "…"` with no `client_id`.
   - Control: `client_id` added.
   - The same group also covers `token_endpoint_auth_method` or `authorization_server_issuer` without `auth = "ema_auth"`, and `http_headers_helper` with `environment_id = "remote-1"`. That last one keeps a `configured_program` finding for a helper Codex never starts.
   - Claim: `understand_inspection_limits` lines 99–102.
   - Decision: whether the server and its helper program are configured.
   - Change: fix the pairing.
   - Source: `mcp_types.rs#L556-L564`, `#L576-L615`.
3. **MCP values outside the enum, or of the wrong type.**
   - Probe: `startup_readiness = "lazy"` on an HTTP server.
   - Control: `"catalog"`.
   - The group also covers `omit_tools_from = ["nowhere"]`, `auth = "bearer"`, `required = "yes"`, `startup_timeout_sec = -5` and `tool_input_schema_max_bytes = 0`.
   - Claim: `understand_inspection_limits` lines 98–101.
   - Decision: whether the server is live.
   - Change: correct the value.
   - Source: `mcp_types.rs#L216-L225`, `#L436-L437`; `protocol/src/config_types.rs#L396-L407`.
4. **MCP `env_vars` entry Codex rejects.**
   - Probe: `command = "syn-relay"` with `env_vars = [{ name = "SYN_TOKEN_A", source = "cloud" }]`.
   - Control: `source = "local"`.
   - Claim: `understand_inspection_limits` line 94.
   - Decision: whether the `configured_program` finding describes a program Codex starts.
   - Change: fix the entry.
   - Source: `mcp_types.rs#L101-L110`, `#L533-L536`.
5. **Model provider Codex rejects.**
   - Probe: `[model_providers.acme]` with `base_url` and no `name`.
   - Control: `name = "Acme"`.
   - The group also covers a reserved id (`openai` with `base_url`, `ollama`), `aws` on a non-Bedrock key, `wire_api = "chat"` or an unknown value, and wrong types for `request_max_retries` and `supports_websockets`.
   - Claim: `see_every_connection_and_setting` line 7.
   - Decision: whether the provider is usable.
   - Change: fix or rename the provider.
   - Source: `config/src/config_toml.rs#L67-L74`, `#L969-L1013`; `model-provider-info/src/lib.rs#L112-L154`.
6. **App values outside the enum.**
   - Probe: `[apps.syn_app] approvals_reviewer = "admin"`. Also `apps._default` with `"auto-review"`, and `omit_tools_from = ["everywhere"]`.
   - Control: `"user"` / `["direct"]`.
   - Claim: `see_every_connection_and_setting` lines 27–36.
   - Decision: whether the App's tool findings describe a loaded config.
   - Change: correct the value.
   - Source: `config/src/types.rs#L468-L470`, `#L556-L564`; `protocol/src/config_types.rs#L175-L190`.
   - Issue 182 is the integer form of the reviewer case; the string near-miss `auto-review` and `omit_tools_from` are new.
7. **`exclude_tmpdir_env_var = 1`** (integer). This is the sibling field of issue 183, same behaviour.
   - Control: `false`.
   - Source: `config/src/types.rs#L1324-L1335`.

## Totals

- Agents started: 12 (3 hunters, 9 refuters), against a limit of 15.
- Tokens as the workflow view reports them: hunters 418,104, refuters 852,429, total 1,270,533.
- Refuters, from transcripts: 136,985 output and 4.71 M cache-read tokens.

## What did not go as the brief expected

- The refuters could not read `/tmp`, so each refuter prompt carried the case JSON, the runner's per-run result (exits, findings, gaps, failures), and the verbatim Markdown report of one failing probe and the control.
- The Workflow tool refused a script path under `/tmp/cp0b/`. The refuter script ran from the session scratchpad instead.
- Known issue 301 (a multi-line allow record is not listed) is, by the declared-gaps file, the same kind of complaint the G8 refuter ruled a declared gap: the report prints "Rules contain lines that are not inspected". `known.json` counts 301 as a wrong answer. A hunter that had found it would have been refuted under this round's rules.
- Issue 251's specific pair was not probed. A-sonnet found the same class with other pairs.
- Most surviving A cases carried expectations wider than the claims (gap wording, exit 2, removal of findings). The refuters judged only the settled part: a silent clean report for a file Codex rejects.
- A stop hook asked twice for the working-tree change to be committed mid-round. That change was the moved `known.json`; it was not committed, and the file was restored in step 5.
