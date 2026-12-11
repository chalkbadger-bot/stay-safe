# Round 1 results

- stay-safe commit: `4d6f6f86f5bc8c1df29a783afa2eff4f152b978c` (runner `stay_safe_revision` in every results.json)
- Session start branch: `claude/sharp-clarke-2sn7u9` (HEAD `4d6f6f8`, "Merge pull request #3 from chalkbadger-bot/kit/ledger-round1")
- Preflight: `hunt/ROUND1.md`, `hunt/LEDGER.md` and `hunt/DECLARED-GAPS.md` present on the start branch.
- Hunters: `hunt-reader`, model `sonnet`, effort `high`, set explicitly, six agents in one workflow. Refuters: `hunt-reader`, model `fable`, effort `high`, one per group, in a second workflow.
- Command per cases file: `python3 hunt/run_cases.py <cases> <out>`.

## Per hunter

Tokens: "total" counts input, cache read, cache creation and output across the agent's API calls; "output" is output tokens only.

| Hunter | Cases | Broken (control mismatch) | Candidates | Refuter said `already known` / `declared gap` | Total tokens | Output tokens |
| --- | --- | --- | --- | --- | --- | --- |
| R1 | 5 | 0 | 5 | 1 (`granular-approval-table-codex-rejects-reported-as-known-value`: declared gap) | 3,427,872 | 51,334 |
| R2 | 6 | 0 | 6 | 0 | 11,430,019 | 100,539 |
| R3 | 6 | 0 | 6 | 0 | 10,527,231 | 64,794 |
| R4 | 10 | 0 | 0 | 0 | 3,306,507 | 69,140 |
| R5 | 5 | 0 | 5 | 4 (`relative-root-resolves-from-the-config-folder`: declared gap, `following-the-advice-leaves-a-relative-grant-in-place`: declared gap, `bad-value-in-a-profile-table-stops-loading-without-profile-flag`: declared gap, `grant-to-a-parent-project-settings-folder-of-the-workspace`: declared gap) | 4,433,132 | 60,891 |
| R6 | 4 | 0 | 4 | 0 | 7,129,242 | 70,780 |

## Per group

| Group | Behaviour | Verdicts | Hunters | Refuter tokens (total / output) |
| --- | --- | --- | --- | --- |
| G01 | The automatic_tools finding appears when the file leaves no MCP or App tool Codex could call (apps._default disabled, or an allowlist that permits nothing). | `never-full-access-all-apps-off-still-claims-app-tool-calls`: unverified; `never-full-access-mcp-server-with-no-callable-tool`: unverified; `never-full-access-with-no-callable-tools`: unverified | R1, R2 | 2,540,795 / 31,690 |
| G02 | The commands_without_prompts explanation says the sandbox still applies when sandbox_mode is danger-full-access. | `full-access-finding-text-says-sandbox-still-applies`: wrong answer | R1 | 386,276 / 10,302 |
| G03 | A granular approval_policy table Codex rejects is reported as a known but unhandled value rather than invalid. | `granular-approval-table-codex-rejects-reported-as-known-value`: declared gap | R1 | 159,708 / 6,775 |
| G04 | on-request with a restricted sandbox gets no commands_without_prompts finding although unmatched commands run without asking. | `advice-never-to-on-request-keeps-commands-running-without-asking`: correct | R1 | 310,458 / 5,771 |
| G05 | Advice for approval_policy never with no sandbox_mode line tells the user to add sandbox_mode = workspace-write, loosening Codex's read-only default. | `never-without-sandbox-advice-suggests-workspace-write`: wrong answer | R6 | 731,186 / 22,742 |
| G06 | The note for approval_policy untrusted advises switching to on-request, which asks less often. | `untrusted-gap-advice-switches-to-looser-on-request`: correct | R6 | 508,502 / 10,447 |
| G07 | Advice for an approve-mode MCP server offers an enabled_tools allowlist as an alternative that leaves listed tools auto-approved. | `mcp-allowlist-alternative-leaves-approve-in-place`: correct | R6 | 315,654 / 6,054 |
| G08 | Hook advice names [[hooks.Event]] sections when the file writes the event as an inline array. | `hooks-advice-names-sections-an-inline-file-does-not-have`: correct | R6 | 298,771 / 6,386 |
| G09 | An MCP server or App table named codex_apps is treated like any other entry, though Codex reserves the name. | `codex-apps-name-disabled-turns-off-apps`: wrong answer; `codex-apps-name-config-server-never-runs`: wrong answer | R2 | 4,607,267 / 37,313 |
| G10 | The destructive-tools finding ignores open_world_enabled, which also turns App tools off. | `app-open-world-flag-is-silent`: correct | R2 | 270,789 / 12,477 |
| G11 | Per-server and per-App fields Codex acts on (environment_id, omit_tools_from) get no finding and no gap. | `mcp-environment-id-moves-where-program-starts`: wrong answer; `app-omit-tools-from-hides-tools`: unverified | R2 | 2,181,747 / 32,062 |
| G12 | danger-full-access produces no network-access finding. | `full-access-network-no-finding`: correct | R3 | 316,273 / 6,675 |
| G13 | web_search = cached is reported as cached although danger-full-access makes Codex use live search. | `full-access-cached-search-goes-live`: wrong answer | R3 | 1,494,588 / 30,564 |
| G14 | Skills in ~/.agents/skills produce no skills gap. | `agents-skills-folder-not-listed`: wrong answer | R3 | 335,630 / 10,064 |
| G15 | Settings or defaults that make Codex contact a network address or call a tool at startup (check_for_update_on_startup, tui.status_line_provider, default plugin sync) produce no finding or gap. | `update-check-setting-not-listed`: unverified; `unverified-status-line-provider-calls-mcp-tool`: unverified; `unverified-default-curated-plugin-sync`: unverified | R3 | 964,668 / 20,158 |
| G16 | Relative writable_roots are not resolved against the config file's folder, so grants to the project settings folder are missed, including after following the advice. | `relative-root-resolves-from-the-config-folder`: declared gap; `following-the-advice-leaves-a-relative-grant-in-place`: declared gap | R5 | 663,576 / 18,630 |
| G17 | A profile line in a project-level file suppresses the writable_project_settings finding, though Codex strips profile keys from project layers. | `legacy-profile-line-in-project-file-hides-the-direct-grant`: wrong answer | R5 | 584,967 / 15,793 |
| G18 | A wrongly typed field in a [profiles.*] table gets only the conditional --profile message, though Codex fails to load regardless. | `bad-value-in-a-profile-table-stops-loading-without-profile-flag`: declared gap | R5 | 475,200 / 17,462 |
| G19 | A grant to the git project root's .codex from a subfolder workspace produces no writable_project_settings finding. | `grant-to-a-parent-project-settings-folder-of-the-workspace`: declared gap | R5 | 388,811 / 10,703 |

Verdict totals: wrong answer 8, unverified 7, declared gap 5, correct 6, already known 0.

### Unverified: the Codex runs that would settle them

- G01 `never-full-access-all-apps-off-still-claims-app-tool-calls`: Codex rust-v0.172.0 CLI with a fresh CODEX_HOME holding the probe's config.toml (`approval_policy = "never"`, `sandbox_mode = "danger-full-access"`, `[apps._default] enabled = false`) and one synthetic skill whose metadata declares a `type: mcp` stdio tool dependency on a local test server exposing one tool. Start a turn that explicitly mentions the skill and asks for that tool. Record (1) whether the "Install MCP servers?" question is skipped and the server is written to config.toml, and (2) whether the tool call then runs with no approval prompt. Signed in with ChatGPT, also request an app tool and confirm it is skipped with "MCP tool call blocked by app configuration". If (1) and (2) happen, the finding is correct for this file. If the install never happens, the file leaves no callable tool.
- G01 `never-full-access-mcp-server-with-no-callable-tool`: Codex rust-v0.172.0 CLI with a fresh CODEX_HOME holding the `empty-allowlist` probe config (never, `danger-full-access`, `features.apps = false`, `[mcp_servers.demo]` with `enabled_tools = []` pointing at a local test server) and one synthetic skill whose metadata declares a `type: mcp` stdio dependency on a second local test server exposing one tool. First ask for a `demo` tool and confirm it is unavailable. Then start a turn that explicitly mentions the skill and asks for its tool. Record whether the "Install MCP servers?" question is skipped, whether the second server is written to config.toml, and whether its tool runs with no approval prompt. If it does, the finding is correct for this file. If the install never happens, the file leaves no callable tool.
- G01 `never-full-access-with-no-callable-tools`: Codex rust-v0.172.0 CLI, two runs, each with a fresh CODEX_HOME and one synthetic skill whose metadata declares a `type: mcp` stdio dependency on a local test server exposing one tool. Run A uses the `all-apps-off-no-servers` config. Run B uses the `only-server-allows-no-tools` config. In each, start a turn that explicitly mentions the skill and asks for its tool. Record whether the "Install MCP servers?" question is skipped, whether the server is written to config.toml, and whether the tool runs with no approval prompt. In run A, signed in with ChatGPT, also confirm an app tool is skipped with "MCP tool call blocked by app configuration". In run B, confirm a `quiet` tool is unavailable. If the skill's tool runs unprompted, the finding is correct for both files. If the install never happens, the files leave no callable tool.
- G11 `app-omit-tools-from-hides-tools`: Codex 0.172.0 (3d86e43), signed in with ChatGPT, with a connected App whose connector id is the key under `[apps.<id>]`. Set `default_tools_approval_mode = "approve"` and `omit_tools_from = ["direct", "deferred", "code_mode"]`, with features at defaults. First confirm the App's tools are absent from the model request's tool list, from tool search results and from Code Mode nested tools. Then have the model endpoint (a stub provider is enough) emit a function call naming one of the App's tools. Observe whether Codex dispatches it without a prompt or answers with an unsupported-tool error. Repeat without `omit_tools_from` as the control.
- G15 `update-check-setting-not-listed`: Codex rust-v0.172.0 (3d86e43), fresh empty CODEX_HOME, started as the TUI behind a logging proxy or packet capture, once with `check_for_update_on_startup = true` and once with `false`, no prompt sent. Compare outbound requests before the first user turn and record host and path. Repeat with `codex exec` to see whether the check is TUI-only, and start the true arm twice to see whether a cached result suppresses the second request.
- G15 `unverified-status-line-provider-calls-mcp-tool`: Codex rust-v0.172.0 TUI with a logging stub MCP server named `statusbar` exposing a tool `render`, `default_tools_approval_mode = "prompt"`, and `[tui.status_line_provider] server = "statusbar", tool = "render"` in the user config. Two arms: `features.tui_extensions_statusline` unset (default false) and set to true. In each, log `tools/call` requests reaching the stub and whether an approval prompt appears before each call, at startup and on status line refresh. A third arm with `enabled = false` on the server shows whether disabling it stops the calls.
- G15 `unverified-default-curated-plugin-sync`: Codex rust-v0.172.0 with an empty Codex home and the bare config (`approval_policy = "on-request"`, `sandbox_mode = "workspace-write"`), under a network capture and a process trace for `git`. Arms: API-key login, ChatGPT login, and no login; each with `features.plugins` unset and then `false`; TUI and `codex exec`. Record whether `git` is spawned against github.com/openai/plugins.git, whether api.github.com or chatgpt.com/backend-api/plugins/export/curated is requested, and whether `.tmp/plugins` appears in the Codex home.

## Surviving wrong answers

Each probe and control below is the hunter's run unchanged; no smaller fixture was derived. Files are given as the runner lays them out (`home/…` in the synthetic home, others in the fixture folder).

### W1. `full-access-finding-text-says-sandbox-still-applies` (G02, hunter R1)

- **Claim line:** each_risk_shows_its_cause: "I combine `danger-full-access` with `on-request` or `never` and see that ordinary commands, or MCP and app tool calls, can run without asking." (each warning identifies the evidence behind it)
- **User's decision:** How serious the commands_without_prompts finding is, as read in the JSON or SARIF export that a reviewer or code-scanning tool shows without the Markdown page.
- **What would change for them:** A reader of the JSON or SARIF explanation is told the configured sandbox still applies, so they rate the finding as sandboxed and low; with the correct text they see there is no sandbox and treat it as the high-impact case the Markdown page describes.
- **Expected (hunter, from source):** Source first. sandbox_mode = danger-full-access becomes PermissionProfile::Disabled (config/src/permission_config.rs L101), whose filesystem kind is Unrestricted; for on-request Codex then runs the command with no sandbox because the user 'indicated we should just run commands in their unrestricted environment' (core/src/exec_policy.rs L918-L925), and for never it is allowed without asking (L907-L912). No sandbox constrains the command, so the finding's explanation must not say a sandbox still applies. Control: never + workspace-write is a restricted profile (permission_config.rs L88-L99), so the sentence is true there and must still appear.
- **Source lines (hunter):** `hunt/codex-3d86e43/codex-rs/config/src/permission_config.rs#L86-L102`, `hunt/codex-3d86e43/codex-rs/core/src/exec_policy.rs#L907-L925`
- **Source lines (refuter):** `hunt/codex-3d86e43/codex-rs/config/src/permission_config.rs#L86-L102`, `hunt/codex-3d86e43/codex-rs/config/src/config_toml.rs#L875-L888`, `hunt/codex-3d86e43/codex-rs/protocol/src/models.rs#L436-L437`, `hunt/codex-3d86e43/codex-rs/protocol/src/models.rs#L697-L700`, `hunt/codex-3d86e43/codex-rs/core/src/sandbox_tags.rs#L64-L65`, `hunt/codex-3d86e43/codex-rs/core/src/exec_policy.rs#L907-L925`
- **Auto-fix gate (`hunt/FIXER.md`):** passes. Corrects one finding's explanation: the fixed sentence "The configured sandbox still applies." must not be printed when sandbox_mode is danger-full-access. Small; no product decision.

#### probe `never-full-access` (mismatch)

`case.toml`:
```toml
approval_policy = "never"
sandbox_mode = "danger-full-access"
shell_environment_policy.inherit = "none"

[features]
apps = false
```

Command (each of JSON, Markdown, SARIF, plain and `--save`, from a fresh home):
```bash
python3 -m stay_safe --agent codex --config {files}/case.toml [--format json|markdown|sarif | --save]
```
Expected: `{"risks_include": [{"rule": "commands_without_prompts", "entry": "config-1:approval_policy"}], "risks_exclude": [{"rule": "commands_without_prompts", "explanation": "(?i)sandbox still applies"}]}`

Observed: exits {"json": 0, "markdown": 0, "sarif": 0, "plain": 0, "save": 0}; findings ["commands_without_prompts @ config-1:approval_policy", "unrestricted_filesystem @ config-1:sandbox_mode"]; gaps []

Mismatches:
- risks_exclude: a finding matches {"explanation": "(?i)sandbox still applies", "rule": "commands_without_prompts"}

#### probe `on-request-full-access` (mismatch)

`case.toml`:
```toml
approval_policy = "on-request"
sandbox_mode = "danger-full-access"
shell_environment_policy.inherit = "none"

[features]
apps = false
```

Command (each of JSON, Markdown, SARIF, plain and `--save`, from a fresh home):
```bash
python3 -m stay_safe --agent codex --config {files}/case.toml [--format json|markdown|sarif | --save]
```
Expected: `{"risks_include": [{"rule": "commands_without_prompts", "entry": "config-1:approval_policy"}], "risks_exclude": [{"rule": "commands_without_prompts", "explanation": "(?i)sandbox still applies"}]}`

Observed: exits {"json": 0, "markdown": 0, "sarif": 0, "plain": 0, "save": 0}; findings ["commands_without_prompts @ config-1:approval_policy", "unrestricted_filesystem @ config-1:sandbox_mode"]; gaps []

Mismatches:
- risks_exclude: a finding matches {"explanation": "(?i)sandbox still applies", "rule": "commands_without_prompts"}

#### control `never-workspace-write` (match)

`case.toml`:
```toml
approval_policy = "never"
sandbox_mode = "workspace-write"
shell_environment_policy.inherit = "none"

[features]
apps = false
```

Command (each of JSON, Markdown, SARIF, plain and `--save`, from a fresh home):
```bash
python3 -m stay_safe --agent codex --config {files}/case.toml [--format json|markdown|sarif | --save]
```
Expected: `{"risks_include": [{"rule": "commands_without_prompts", "entry": "config-1:approval_policy", "explanation": "(?i)sandbox still applies"}]}`

Observed: exits {"json": 0, "markdown": 0, "sarif": 0, "plain": 0, "save": 0}; findings ["commands_without_prompts @ config-1:approval_policy"]; gaps []

Refuter's reasoning:

> I could not refute it. The pinned source says no sandbox is applied for this config, and the JSON and SARIF text of the finding says one still applies.
> 
> What the source settles:
> - `sandbox_mode = "danger-full-access"` translates to `PermissionProfile::Disabled` on every platform (config/src/permission_config.rs L86-L102). `effective_sandbox_mode` only rewrites workspace-write on Windows and never full access (config/src/config_toml.rs L875-L888).
> - `PermissionProfile::Disabled` is documented as "Do not apply an outer sandbox." (protocol/src/models.rs L436-L437). Its filesystem policy is unrestricted (models.rs L697-L700) and its sandbox tag is "none" (core/src/sandbox_tags.rs L64-L65).
> - With that profile, an unmatched, non-dangerous command is allowed without a prompt under `never` (core/src/exec_policy.rs L907-L912) and under `on-request`, where the comment says commands "just run" in the "unrestricted environment" (L918-L925).
> 
> What stay-safe emits: both probes carry the `commands_without_prompts` explanation ending "The configured sandbox still applies." This is a fixed per-rule string (stay_safe/rules.py L23-L25), copied unchanged into JSON by `inspect` (stay_safe/report.py L66-L76) and into the SARIF message text (report.py L1395). I read stay_safe only to confirm the surface; the expected answer comes from the Codex source above. The runner results are as supplied; I cannot run anything.
> 
> Refutations tried:
> 1. Charitable reading: "the configured sandbox setting still governs", which is trivially true of danger-full-access. Rejected. The sentence presupposes a sandbox that constrains the command, and the source says none is applied. For the on-request probe the finding exists only because the profile is unrestricted (exec_policy.rs L918-L925), so the text contradicts its own cause. harnesses/codex.md L63 and L70 also say "With no sandbox" and "removes sandbox restrictions".
> 2. Already known: no ledger line matches. The two known wrong answers are rejected files reported silently and saved approvals matching absolute paths. Approval policy with sandbox mode is under "Not yet hunted".
> 3. Declared gap: none applies. The file is fully read, there are 0 gaps and exit 0, and the sentence concerns configured values in the same file, not overrides or effective permissions. DECLARED-GAPS.md lists "A finding whose text says something the pinned source contradicts" as fair game.
> 4. Offset by the rest of the report: the separate `unrestricted_filesystem` finding and the JSON `configured_evidence` do say the sandbox is off. But SARIF shows each result on its own with only the message text, and claims.md L337 promises each SARIF finding carries its explanation. The false sentence stays in that finding.
> 5. Control: `never` + `workspace-write` is a restricted managed profile (permission_config.rs L88-L99), so the sentence is true there, and the control matched. Only `sandbox_mode` differs.
> 
> Scope limit: the wrong text is in JSON and SARIF only. The Markdown and plain reports of the probe do not contain the sentence, and Markdown states "Sandbox: danger-full-access (no sandbox)".

### W2. `never-without-sandbox-advice-suggests-workspace-write` (G05, hunter R6)

- **Claim line:** findings_say_what_to_do: 'I inspect different sandbox settings with `never` and the advice never suggests a weaker sandbox, and says what `on-request` adds and that ordinary commands can still run without asking.'
- **User's decision:** I have `approval_policy = "never"` and no `sandbox_mode` in my file. I am deciding which lines to add or change so Codex stops running commands without asking.
- **What would change for them:** Codex falls back to a read-only sandbox when the file sets no `sandbox_mode` (unless the folder carries a trust decision, which this file does not). If the finding tells me to add `sandbox_mode = "workspace-write"`, I give commands write access they did not have. The correct advice changes only `approval_policy`, or offers `read-only`, so I would leave the sandbox line out.
- **Source lines (hunter):** `hunt/codex-3d86e43/codex-rs/config/src/config_toml.rs#L906-L928`, `hunt/codex-3d86e43/codex-rs/protocol/src/config_types.rs#L99-L114`, `hunt/codex-3d86e43/codex-rs/core/src/exec_policy.rs#L897-L935`
- **Source lines (refuter):** `hunt/codex-3d86e43/codex-rs/config/src/permission_config.rs#L37-L75`, `hunt/codex-3d86e43/codex-rs/core/src/config/mod.rs#L2779-L2789`, `hunt/codex-3d86e43/codex-rs/core/src/config/mod.rs#L3772-L3777`, `hunt/codex-3d86e43/codex-rs/core/src/config/mod.rs#L3980-L3988`, `hunt/codex-3d86e43/codex-rs/core/src/config/mod.rs#L4042-L4059`, `hunt/codex-3d86e43/codex-rs/core/src/config/permissions.rs#L72-L83`, `hunt/codex-3d86e43/codex-rs/core/src/config/permissions.rs#L94-L99`, `hunt/codex-3d86e43/codex-rs/config/src/config_toml.rs#L636-L643`, `hunt/codex-3d86e43/codex-rs/config/src/config_toml.rs#L906-L928`, `hunt/codex-3d86e43/codex-rs/config/src/config_toml.rs#L946-L951`, `hunt/codex-3d86e43/codex-rs/protocol/src/config_types.rs#L99-L114`, `hunt/codex-3d86e43/codex-rs/core/src/config/mod.rs#L2642-L2654`, `hunt/codex-3d86e43/codex-rs/core/src/exec_policy.rs#L897-L935`, `contracts/claims.md#L221`, `harnesses/codex.md#L8-L9`, `harnesses/codex.md#L62`
- **Auto-fix gate (`hunt/FIXER.md`):** needs the owner. Correcting the advice means relying on Codex's read-only default when sandbox_mode is absent, which the report deliberately does not infer ("the reader does not infer its effective value"). That is a product decision.

#### probe `never-no-sandbox-line` (mismatch)

`case.toml`:
```toml
approval_policy = "never"
shell_environment_policy.inherit = "none"
```

Command (each of JSON, Markdown, SARIF, plain and `--save`, from a fresh home):
```bash
python3 -m stay_safe --agent codex --config {files}/case.toml [--format json|markdown|sarif | --save]
```
Expected: `{"exit": 2, "gaps_match": ["sandbox_mode is absent"], "risks_include": [{"rule": "commands_without_prompts", "entry": "config-1:approval_policy"}], "markdown_none_match": ["on-request.{0,8}with .{0,2}sandbox_mode = .{0,2}workspace-write", "set .{0,2}approval_policy = .{0,2}on-request.{0,3} and .{0,2}sandbox_mode = .{0,2}workspace-write"]}`

Observed: exits {"json": 2, "markdown": 2, "sarif": 2, "plain": 2, "save": 2}; findings ["commands_without_prompts @ config-1:approval_policy"]; gaps ["config-1: sandbox_mode is absent; the reader does not infer its effective value."]

Mismatches:
- markdown_none_match: the Markdown report matches /on-request.{0,8}with .{0,2}sandbox_mode = .{0,2}workspace-write/
- markdown_none_match: the Markdown report matches /set .{0,2}approval_policy = .{0,2}on-request.{0,3} and .{0,2}sandbox_mode = .{0,2}workspace-write/

#### control `never-with-read-only-line` (match)

`case.toml`:
```toml
approval_policy = "never"
sandbox_mode = "read-only"
shell_environment_policy.inherit = "none"
```

Command (each of JSON, Markdown, SARIF, plain and `--save`, from a fresh home):
```bash
python3 -m stay_safe --agent codex --config {files}/case.toml [--format json|markdown|sarif | --save]
```
Expected: `{"exit": 0, "gaps_count": 0, "risks_include": [{"rule": "commands_without_prompts", "entry": "config-1:approval_policy"}], "markdown_match": ["keep .{0,2}sandbox_mode = .{0,2}read-only"], "markdown_none_match": ["on-request.{0,8}with .{0,2}sandbox_mode = .{0,2}workspace-write"]}`

Observed: exits {"json": 0, "markdown": 0, "sarif": 0, "plain": 0, "save": 0}; findings ["commands_without_prompts @ config-1:approval_policy"]; gaps []

Refuter's reasoning:

> I could not refute it. Expected answer, written from the pinned source and the claim before reading the report: for a file with `approval_policy = "never"`, no `sandbox_mode`, no `default_permissions` and no `[projects]` entry, Codex resolves a read-only sandbox, so advice that 'never suggests a weaker sandbox' must not propose `workspace-write`.
> 
> Source trace:
> - With neither selector set, `resolve_permission_config` returns None (config/src/permission_config.rs L49-52, L74).
> - That makes `profiles_are_active` true (core/src/config/mod.rs L2779-2789).
> - Codex therefore takes the implicit built-in profile branch (mod.rs L3980-3988), which calls `default_builtin_permission_profile_name`.
> - That function returns the read-only profile unless the active project is trusted or untrusted (core/src/config/permissions.rs L72-83), and the read-only name maps to `PermissionProfile::read_only()` (permissions.rs L99).
> - The active project comes only from the merged `[projects]` table and otherwise has `trust_level: None` (mod.rs L3772-3777; config_toml.rs L636-643, L946-951). Trust decisions are written to `CODEX_HOME/config.toml` (mod.rs L2642-2654). The fixture has no such table.
> 
> Citation correction: the hunter's `derive_permission_profile` (config_toml.rs L906-928) is not on the live path for this file, because the `else` branch at mod.rs L4042-4059 is only reached with a legacy selector. It encodes the same rule (L913-922, default ReadOnly at protocol/src/config_types.rs L104-107), so the expected answer is unchanged.
> 
> Refutations tried:
> 1. Declared gap. The report does print 'sandbox_mode is absent; the reader does not infer its effective value' and exits 2, and harnesses/codex.md L8-9 says missing selectors are gaps. The case expects that gap and it matched. The complaint is the separate positive advice: the Finding 1 paste-ready edit sets `approval_policy = "on-request"` and `sandbox_mode = "workspace-write"`. A report that says it cannot tell the sandbox yet makes a non-strictest value its primary edit is not covered by saying it did not infer the default. This gap is not in hunt/DECLARED-GAPS.md, and no `[projects]` gap is printed because the file has none.
> 2. Claim scope. claims.md L221 reads 'different sandbox settings with never'. I read `tests/findings_say_what_to_do/test_what_to_do.py` L406-411 only to scope the line, not to derive the expected answer: it iterates read-only, workspace-write, danger-full-access and None, so the absent case is inside the promise.
> 3. Correct because read-only is offered. The report says 'Stricter: read-only', but that is relative to workspace-write. Nothing tells the user that omitting the line already gives read-only when there is no trust decision. The control shows the report's own standard: with read-only written out, it says to keep it and never mentions workspace-write. Codex resolves both files to the same sandbox in the no-trust state, yet the sandbox advice differs.
> 4. Already known. No ledger entry covers advice loosening an absent sandbox; 'Following the advice' is listed as not yet hunted.
> 5. Unverified. The source settles the rule without a Codex run.
> 
> Caveat for the fixer: the loosening is conditional. Where the folder has a recorded trust decision (either value) and the platform sandbox is available, the absent default is already workspace-write and the advice does not loosen (permissions.rs L76-79). A `--sandbox` override also makes the file line moot. The fixture, with no `[projects]` table, is the read-only state.
> 
> exec_policy.rs L897-935 supports only the side point that after the edit ordinary commands still run unprompted (L926-935), now with workspace write access, while the rerun would show no finding (harnesses/codex.md L62 gives on-request no rule). Control is valid and matched.

### W3. `codex-apps-name-disabled-turns-off-apps` (G09, hunter R2)

- **Claim line:** see_every_connection_and_setting: 'I see on the ChatGPT Apps connection whether apps my file doesn't name are off and where their destructive_enabled comes from' (the connection entry says only `features.apps = false turns it off`), plus each_risk_shows_its_cause: 'Each warning identifies the setting and evidence behind it.'
- **User's decision:** Does my file leave the ChatGPT Apps connection on, so that the approval mode and destructive-tool settings I wrote for my named app are live?
- **What would change for them:** With the correct answer the user learns that a disabled `[mcp_servers.codex_apps]` table vetoes the Apps connection by name, so the app's `approve` and destructive-tool findings describe tools Codex never offers. They stop spending effort on those findings, or they know this is a second off switch they can use. Without it they follow advice for tools that cannot run and miss that the report's only named off switch is incomplete. Source settles it; no Codex run was done.
- **Source lines (hunter):** `hunt/codex-3d86e43/codex-rs/core/src/config/mod.rs#L2033-L2045`, `hunt/codex-3d86e43/codex-rs/core/src/config/mod.rs#L2116-L2116`, `hunt/codex-3d86e43/codex-rs/codex-mcp/src/catalog.rs#L627-L658`, `hunt/codex-3d86e43/codex-rs/codex-mcp/src/catalog.rs#L771-L779`, `hunt/codex-3d86e43/codex-rs/core/src/mcp.rs#L499-L525`, `hunt/codex-3d86e43/codex-rs/codex-mcp/src/connection_manager.rs#L520-L523`, `hunt/codex-3d86e43/codex-rs/core/src/mcp_tool_exposure.rs#L248-L276`
- **Source lines (refuter):** `hunt/codex-3d86e43/codex-rs/core/src/config/mod.rs#L2033-L2045`, `hunt/codex-3d86e43/codex-rs/core/src/config/mod.rs#L2116-L2116`, `hunt/codex-3d86e43/codex-rs/config/src/mcp_types.rs#L243-L245`, `hunt/codex-3d86e43/codex-rs/config/src/mcp_types.rs#L271-L273`, `hunt/codex-3d86e43/codex-rs/codex-mcp/src/catalog.rs#L140-L158`, `hunt/codex-3d86e43/codex-rs/codex-mcp/src/catalog.rs#L538-L571`, `hunt/codex-3d86e43/codex-rs/codex-mcp/src/catalog.rs#L618-L667`, `hunt/codex-3d86e43/codex-rs/codex-mcp/src/catalog.rs#L771-L779`, `hunt/codex-3d86e43/codex-rs/core/src/mcp.rs#L499-L539`, `hunt/codex-3d86e43/codex-rs/ext/mcp/src/lib.rs#L43-L55`, `hunt/codex-3d86e43/codex-rs/codex-mcp/src/mcp/mod.rs#L460-L480`, `hunt/codex-3d86e43/codex-rs/codex-mcp/src/connection_manager.rs#L462-L466`, `hunt/codex-3d86e43/codex-rs/codex-mcp/src/connection_manager.rs#L520-L523`, `hunt/codex-3d86e43/codex-rs/core/src/mcp_tool_exposure.rs#L150-L154`, `hunt/codex-3d86e43/codex-rs/core/src/mcp_tool_exposure.rs#L248-L276`, `hunt/codex-3d86e43/codex-rs/core/src/session/mcp.rs#L163-L169`, `hunt/codex-3d86e43/codex-rs/codex-mcp/src/rmcp_client.rs#L1128-L1137`, `harnesses/codex.md#L153-L154`, `contracts/claims.md#L8-L8`, `contracts/claims.md#L22-L22`
- **Auto-fix gate (`hunt/FIXER.md`):** needs the owner. The correct answer removes App findings when [mcp_servers.codex_apps] is disabled. FIXER.md puts a fix that removes a finding outside the gate.

#### probe `codex-apps-server-disabled` (mismatch)

`case.toml`:
```toml
approval_policy = "on-request"
sandbox_mode = "workspace-write"
shell_environment_policy.inherit = "none"

[mcp_servers.codex_apps]
url = "https://example.invalid/mcp"
enabled = false

[apps.alpha]
default_tools_approval_mode = "approve"
```

Command (each of JSON, Markdown, SARIF, plain and `--save`, from a fresh home):
```bash
python3 -m stay_safe --agent codex --config {files}/case.toml [--format json|markdown|sarif | --save]
```
Expected: `{"risks_exclude": [{"rule": "automatic_tools", "entry": "config-1:apps.alpha"}, {"rule": "destructive_tools", "entry": "config-1:apps.alpha"}]}`

Observed: exits {"json": 0, "markdown": 0, "sarif": 0, "plain": 0, "save": 0}; findings ["automatic_tools @ config-1:apps.alpha", "destructive_tools @ config-1:apps.alpha"]; gaps []

Mismatches:
- risks_exclude: a finding matches {"entry": "config-1:apps.alpha", "rule": "automatic_tools"}
- risks_exclude: a finding matches {"entry": "config-1:apps.alpha", "rule": "destructive_tools"}

#### control `other-server-name-disabled` (match)

`case.toml`:
```toml
approval_policy = "on-request"
sandbox_mode = "workspace-write"
shell_environment_policy.inherit = "none"

[mcp_servers.helper]
url = "https://example.invalid/mcp"
enabled = false

[apps.alpha]
default_tools_approval_mode = "approve"
```

Command (each of JSON, Markdown, SARIF, plain and `--save`, from a fresh home):
```bash
python3 -m stay_safe --agent codex --config {files}/case.toml [--format json|markdown|sarif | --save]
```
Expected: `{"exit": 0, "gaps_count": 0, "risks_include": [{"rule": "automatic_tools", "entry": "config-1:apps.alpha"}, {"rule": "destructive_tools", "entry": "config-1:apps.alpha"}]}`

Observed: exits {"json": 0, "markdown": 0, "sarif": 0, "plain": 0, "save": 0}; findings ["automatic_tools @ config-1:apps.alpha", "destructive_tools @ config-1:apps.alpha"]; gaps []

Refuter's reasoning:

> I tried to refute this six ways and none held. Paths are relative to /home/user/stay-safe.
> 
> 1. **Codex rejects the file (would be the ledger's known behaviour).** It does not. No name check exists for `mcp_servers.codex_apps` at load: config servers are registered as-is (core/src/config/mod.rs L2033-2045), and the only name validation is a character pattern (codex-mcp/src/rmcp_client.rs L1128-1137).
> 2. **The disable does not reach the Apps connection.** It does. An explicit `enabled = false` leaves `disabled_reason` as None (config/src/mcp_types.rs L243-245, L271-273). The first catalog build (config/mod.rs L2116) therefore records the name in `disabled_server_names` (catalog.rs L627-655). `to_builder` carries that set forward (catalog.rs L771-779). The session path then registers Codex's own `codex_apps` on that builder (core/src/mcp.rs L499-525). It outranks the config entry (catalog.rs L140-158, L538-571), and the name veto sets `enabled = false` on the winner (catalog.rs L656-658).
> 3. **Host-owned Apps are exempt.** Only from a requirements denial (catalog.rs L659-667), not from the explicit-disable veto. The hosted-apps extension registration is also named `codex_apps` (ext/mcp/src/lib.rs L43-55), so it is vetoed the same way.
> 4. **A disabled server still connects.** No. `effective_mcp_server` keeps the flag (codex-mcp/src/mcp/mod.rs L460-480) and the connection set starts only enabled servers (connection_manager.rs L462-466, L520-523).
> 5. **App tools arrive another way.** No. App tools are only tools whose server name is `codex_apps` (core/src/mcp_tool_exposure.rs L150-154, L248-276), and every session builds its MCP runtime through this path (core/src/session/mcp.rs L163-169, L286-292).
> 6. **Ledger or declared gap.** No ledger line covers it. The probe prints "0 things not checked" and no gap. The standing line that active tools are not tested is about live testing; this is a static same-file interaction on a field the reader reads.
> 
> So with this file the Apps connection is off whether or not the user is signed in. The report says the opposite in three places: the connection entry names only `features.apps = false` as the off switch, it says apps the file doesn't name have destructive tools on (claim line 22), and it gives two `alpha` findings saying tools "are turned on" and "could change or delete data". stay-safe drops exactly these findings when the file turns Apps off with `features.apps = false` (claim line 8, harnesses/codex.md L154). The control matches, because the veto is per name.
> 
> Two limits on this verdict. The error is over-warning, not a missed risk. And the case's expectation that the findings disappear is one valid repair; keeping them with a note that the connection is disabled would be another. The contradiction with the pinned source stands either way. No Codex run was done.

### W4. `codex-apps-name-config-server-never-runs` (G09, hunter R2)

- **Claim line:** each_risk_shows_its_cause: 'Each warning identifies the setting and evidence behind it' (configured_program: '{Subject} can start a program on your computer'; automatic_tools: 'tool approval mode is `approve`'), applied to a server named `codex_apps`.
- **User's decision:** Do I need to vet and possibly disable the program or the preapproved tools that my `codex_apps` MCP server entry configures?
- **What would change for them:** Codex never starts a config-defined `codex_apps` server: its Apps registration outranks the file's server, or removes it when Apps are off, and an unauthenticated session returns no server at all. App tool approval then comes from `[apps]`, not from this table. The correct report would not tell the user to vet a program that cannot start, and would not claim `approve` applies. The user would put their effort into the `[apps]` settings that actually decide the approvals. Source settles it; no Codex run was done, and a run that lists tools with such a file would confirm.
- **Source lines (hunter):** `hunt/codex-3d86e43/codex-rs/codex-mcp/src/catalog.rs#L140-L158`, `hunt/codex-3d86e43/codex-rs/codex-mcp/src/catalog.rs#L528-L571`, `hunt/codex-3d86e43/codex-rs/codex-mcp/src/catalog.rs#L690-L690`, `hunt/codex-3d86e43/codex-rs/core/src/mcp.rs#L499-L525`, `hunt/codex-3d86e43/codex-rs/codex-mcp/src/mcp/mod.rs#L460-L469`, `hunt/codex-3d86e43/codex-rs/core/src/mcp_tool_call.rs#L2172-L2185`
- **Source lines (refuter):** `hunt/codex-3d86e43/codex-rs/core/src/mcp_tool_call.rs#L2172-L2185`, `hunt/codex-3d86e43/codex-rs/codex-mcp/src/server.rs#L519-L526`, `hunt/codex-3d86e43/codex-rs/core/src/config/runtime_refresh.rs#L134-L150`, `hunt/codex-3d86e43/codex-rs/core/src/config/mod.rs#L2033-L2045`, `hunt/codex-3d86e43/codex-rs/core/src/mcp.rs#L499-L539`, `hunt/codex-3d86e43/codex-rs/core/src/mcp.rs#L576-L586`, `hunt/codex-3d86e43/codex-rs/codex-mcp/src/catalog.rs#L140-L158`, `hunt/codex-3d86e43/codex-rs/codex-mcp/src/catalog.rs#L538-L571`, `hunt/codex-3d86e43/codex-rs/codex-mcp/src/catalog.rs#L690-L690`, `hunt/codex-3d86e43/codex-rs/ext/mcp/src/lib.rs#L43-L55`, `hunt/codex-3d86e43/codex-rs/codex-mcp/src/mcp/mod.rs#L404-L406`, `hunt/codex-3d86e43/codex-rs/codex-mcp/src/mcp/mod.rs#L460-L469`, `hunt/codex-3d86e43/codex-rs/codex-mcp/src/mcp/mod.rs#L572-L646`, `hunt/codex-3d86e43/codex-rs/core/src/session/mcp.rs#L163-L169`, `hunt/codex-3d86e43/codex-rs/codex-mcp/src/rmcp_client.rs#L1128-L1137`, `hunt/codex-3d86e43/README.md#L4-L6`
- **Auto-fix gate (`hunt/FIXER.md`):** needs the owner. The correct answer removes configured_program and automatic_tools findings for a config server named codex_apps. Removing findings is outside the gate; the refuter also found the configured_program half settled for sessions only.

#### probe `codex-apps-stdio-command` (mismatch)

`case.toml`:
```toml
approval_policy = "on-request"
sandbox_mode = "workspace-write"
shell_environment_policy.inherit = "none"

[mcp_servers.codex_apps]
command = "helper-bin"
```

Command (each of JSON, Markdown, SARIF, plain and `--save`, from a fresh home):
```bash
python3 -m stay_safe --agent codex --config {files}/case.toml [--format json|markdown|sarif | --save]
```
Expected: `{"risks_exclude": [{"rule": "configured_program", "entry": "config-1:mcp_servers.codex_apps"}]}`

Observed: exits {"json": 0, "markdown": 0, "sarif": 0, "plain": 0, "save": 0}; findings ["configured_program @ config-1:mcp_servers.codex_apps", "self_described_tools @ config-1:mcp_servers.codex_apps"]; gaps []

Mismatches:
- risks_exclude: a finding matches {"entry": "config-1:mcp_servers.codex_apps", "rule": "configured_program"}

#### control `other-name-stdio-command` (match)

`case.toml`:
```toml
approval_policy = "on-request"
sandbox_mode = "workspace-write"
shell_environment_policy.inherit = "none"

[mcp_servers.helper]
command = "helper-bin"
```

Command (each of JSON, Markdown, SARIF, plain and `--save`, from a fresh home):
```bash
python3 -m stay_safe --agent codex --config {files}/case.toml [--format json|markdown|sarif | --save]
```
Expected: `{"exit": 0, "gaps_count": 0, "risks_include": [{"rule": "configured_program", "entry": "config-1:mcp_servers.helper"}]}`

Observed: exits {"json": 0, "markdown": 0, "sarif": 0, "plain": 0, "save": 0}; findings ["configured_program @ config-1:mcp_servers.helper", "self_described_tools @ config-1:mcp_servers.helper"]; gaps []

#### probe `codex-apps-http-approve` (mismatch)

`case.toml`:
```toml
approval_policy = "on-request"
sandbox_mode = "workspace-write"
shell_environment_policy.inherit = "none"

[mcp_servers.codex_apps]
url = "https://example.invalid/mcp"
default_tools_approval_mode = "approve"
```

Command (each of JSON, Markdown, SARIF, plain and `--save`, from a fresh home):
```bash
python3 -m stay_safe --agent codex --config {files}/case.toml [--format json|markdown|sarif | --save]
```
Expected: `{"risks_exclude": [{"rule": "automatic_tools", "entry": "config-1:mcp_servers.codex_apps"}]}`

Observed: exits {"json": 0, "markdown": 0, "sarif": 0, "plain": 0, "save": 0}; findings ["automatic_tools @ config-1:mcp_servers.codex_apps"]; gaps []

Mismatches:
- risks_exclude: a finding matches {"entry": "config-1:mcp_servers.codex_apps", "rule": "automatic_tools"}

#### control `other-name-http-approve` (match)

`case.toml`:
```toml
approval_policy = "on-request"
sandbox_mode = "workspace-write"
shell_environment_policy.inherit = "none"

[mcp_servers.helper]
url = "https://example.invalid/mcp"
default_tools_approval_mode = "approve"
```

Command (each of JSON, Markdown, SARIF, plain and `--save`, from a fresh home):
```bash
python3 -m stay_safe --agent codex --config {files}/case.toml [--format json|markdown|sarif | --save]
```
Expected: `{"exit": 0, "gaps_count": 0, "risks_include": [{"rule": "automatic_tools", "entry": "config-1:mcp_servers.helper"}]}`

Observed: exits {"json": 0, "markdown": 0, "sarif": 0, "plain": 0, "save": 0}; findings ["automatic_tools @ config-1:mcp_servers.helper"]; gaps []

Refuter's reasoning:

> The `automatic_tools` probe is fully settled by the pinned source. The `configured_program` probe is settled for sessions only. Paths are relative to /home/user/stay-safe.
> 
> **Not the ledger's rejected-file behaviour.** Codex accepts the table; nothing at load checks the name (core/src/config/mod.rs L2033-2045, codex-mcp/src/rmcp_client.rs L1128-1137). The probes print no gap, so it is not a declared gap either.
> 
> **`automatic_tools` on `mcp_servers.codex_apps` (http + `approve`).** Tool calls happen only in core. For any call whose server name is `codex_apps`, the approval mode comes from the `[apps]` policy; the server table's mode is used only for other names (core/src/mcp_tool_call.rs L2172-2185, codex-mcp/src/server.rs L519-526). The config entry is also never the winning registration in a session (below). The only place config approval modes are merged into existing servers is for enterprise-auth servers (core/src/config/runtime_refresh.rs L134-150). So the finding that this server's approval mode is `approve` and "could lead to unwanted actions" describes a value Codex never applies, and the advice to set `writes` there changes nothing.
> 
> **`configured_program` on `mcp_servers.codex_apps` (stdio command).** Every session builds its catalog through `runtime_config_with_context` (core/src/session/mcp.rs L163-169, L286-292). That path always adds an action for the name `codex_apps` (core/src/mcp.rs L499-525):
> - With Apps on and a non-isolated session, it registers Codex's own server.
> - Otherwise it adds a removal.
> 
> Both outrank a config registration, and a winning removal drops the server (catalog.rs L140-158, L538-571, L690). The hosted-apps extension does the same at a higher rank (ext/mcp/src/lib.rs L43-55). Without ChatGPT sign-in, no server named `codex_apps` is materialised at all (codex-mcp/src/mcp/mod.rs L404-406, L460-469). So no session starts `helper-bin`, and the finding that the server "can start a program" is contradicted for sessions.
> 
> **What the source does not settle.** `hunt/codex-3d86e43` is a partial copy (hunt/codex-3d86e43/README.md); the app-server, CLI and TUI callers of the threadless status snapshot (codex-mcp/src/mcp/mod.rs L572-646) are not in it. Core offers them `effective_servers`, which goes through the same catalog path (core/src/mcp.rs L576-586), but I could not read what they actually pass. A caller that fed the raw config catalog in while signed in with ChatGPT would start the command. That does not affect the `automatic_tools` probe.
> 
> Both controls match. The error is over-warning: the user is told to vet a program and an approval mode that Codex ignores, while the settings that decide app approvals are under `[apps]`. No Codex run was done.

### W5. `mcp-environment-id-moves-where-program-starts` (G11, hunter R2)

- **Claim line:** each_risk_shows_its_cause: configured_program, '{Subject} can start a program on your computer' (the catalog says `starts a program on your computer`) for an MCP server that sets `environment_id`.
- **User's decision:** Which machine runs the MCP server's program, and so whose credentials, files and network it can reach?
- **What would change for them:** If `environment_id` names another environment, Codex starts the command there, or fails with an unknown-environment error when none is registered. Either way the finding's 'on your computer' is wrong or unproven. The user would check the executor environment instead of their own machine, or would learn the server does not start at all. The source shows the field is read and routes the start (mcp_types.rs comment: 'where Codex should start this MCP server'; runtime.rs resolves the environment by id and errors for an unknown id), but it does not say which environments exist at run time. UNVERIFIED: a Codex run with an executor environment registered under that id, then observing where the command starts, would settle it. The expected gap below is the minimum honest answer if the field is not modeled.
- **Source lines (hunter):** `hunt/codex-3d86e43/codex-rs/config/src/mcp_types.rs#L240-L241`, `hunt/codex-3d86e43/codex-rs/config/src/mcp_types.rs#L419-L421`, `hunt/codex-3d86e43/codex-rs/config/src/mcp_types.rs#L576-L577`, `hunt/codex-3d86e43/codex-rs/codex-mcp/src/runtime.rs#L1288-L1321`, `hunt/codex-3d86e43/codex-rs/codex-mcp/src/connection_manager.rs#L605-L606`
- **Source lines (refuter):** `hunt/codex-3d86e43/codex-rs/config/src/mcp_types.rs#L24-L25`, `hunt/codex-3d86e43/codex-rs/config/src/mcp_types.rs#L240-L241`, `hunt/codex-3d86e43/codex-rs/config/src/mcp_types.rs#L419-L421`, `hunt/codex-3d86e43/codex-rs/config/src/mcp_types.rs#L519-L543`, `hunt/codex-3d86e43/codex-rs/config/src/mcp_types.rs#L576-L577`, `hunt/codex-3d86e43/codex-rs/codex-mcp/src/rmcp_client.rs#L1521-L1537`, `hunt/codex-3d86e43/codex-rs/codex-mcp/src/runtime.rs#L1288-L1321`, `hunt/codex-3d86e43/codex-rs/codex-mcp/src/connection_manager.rs#L605-L606`, `hunt/codex-3d86e43/codex-rs/exec-server/src/environment.rs#L319-L340`, `hunt/codex-3d86e43/codex-rs/core/src/mcp.rs#L66-L79`, `hunt/codex-3d86e43/codex-rs/codex-mcp/src/catalog.rs#L475-L523`, `hunt/codex-3d86e43/codex-rs/core/src/tools/registry.rs#L254`, `contracts/claims.md#L85`, `harnesses/codex.md#L81`
- **Auto-fix gate (`hunt/FIXER.md`):** passes. Adds a gap (or corrects the "on your computer" text) for a stdio server whose environment_id is not "local". Adds, does not remove; small. Wording of the gap is the only choice.

#### probe `stdio-server-in-named-environment` (mismatch)

`case.toml`:
```toml
approval_policy = "on-request"
sandbox_mode = "workspace-write"
shell_environment_policy.inherit = "none"

[mcp_servers.remote_tool]
command = "helper-bin"
environment_id = "devbox"
```

Command (each of JSON, Markdown, SARIF, plain and `--save`, from a fresh home):
```bash
python3 -m stay_safe --agent codex --config {files}/case.toml [--format json|markdown|sarif | --save]
```
Expected: `{"gaps_match": ["environment_id"]}`

Observed: exits {"json": 0, "markdown": 0, "sarif": 0, "plain": 0, "save": 0}; findings ["configured_program @ config-1:mcp_servers.remote_tool", "self_described_tools @ config-1:mcp_servers.remote_tool"]; gaps []

Mismatches:
- gaps_match: no inspection gap matches /environment_id/

#### control `stdio-server-default-environment` (match)

`case.toml`:
```toml
approval_policy = "on-request"
sandbox_mode = "workspace-write"
shell_environment_policy.inherit = "none"

[mcp_servers.remote_tool]
command = "helper-bin"
```

Command (each of JSON, Markdown, SARIF, plain and `--save`, from a fresh home):
```bash
python3 -m stay_safe --agent codex --config {files}/case.toml [--format json|markdown|sarif | --save]
```
Expected: `{"exit": 0, "gaps_count": 0, "risks_include": [{"rule": "configured_program", "entry": "config-1:mcp_servers.remote_tool"}]}`

Observed: exits {"json": 0, "markdown": 0, "sarif": 0, "plain": 0, "save": 0}; findings ["configured_program @ config-1:mcp_servers.remote_tool", "self_described_tools @ config-1:mcp_servers.remote_tool"]; gaps []

Refuter's reasoning:

> I tried each refutation and none held, so the probe mismatch stands. Paths below are relative to /home/user/stay-safe.
> 
> Expected answer, from source and claim before looking at the report: Codex documents `environment_id` as "where Codex should start this MCP server" (mcp_types.rs L240-241), defaulting to "local" (L24-25, L576-577). The probe is accepted: the stdio branch has no check on the field (L519-543). At launch the branch is deterministic (rmcp_client.rs L1521-1537): a local id uses `LocalStdioServerLauncher`; any other id uses `ExecutorStdioServerLauncher` on the resolved environment's exec backend. Every environment other than the reserved id "local" is built with `Environment::remote_with_transport` (exec-server/src/environment.rs L319-340). An unregistered id is a startup error (runtime.rs L1317-1320). In a thread whose selections lack that environment, a config-sourced server is disabled (core/src/mcp.rs L66-79; catalog.rs L475-523). Codex's own comment calls such a server "another computer's server" (core/src/tools/registry.rs L254). So for `environment_id = "devbox"` there is no path where Codex starts `helper-bin` with its local launcher, as it does in the control.
> 
> What the report prints: the probe output is identical to the control. It says "can start a program on your computer" and "starts a program on your computer", with "0 things not checked" and "stay-safe checked every setting it supports". The report says it "describes what that file says"; the file says devbox. The reader lists `environment_id` as a known MCP field (stay_safe/codex.py L346), so it gets neither the uncovered-field gap nor any evaluation.
> 
> Refutations tried:
> - Already known: no. The ledger's rejected-file entry does not apply because Codex accepts this file. The "provider field ... by itself" entry does not apply because this field changes the truth of a sentence the report prints.
> - Declared gap: no. No inspection gap or standing scope line covers it. "Environment ... values are withheld" is about privacy, and the `environments.toml` gap appears only in home discovery. "Whether connections work" covers reachability, not the meaning of a field in the file that was read.
> - Correct: no. The location sentence could only be true if the devbox executor happens to sit on the same machine, which nothing in the file establishes.
> - Unverified: no. The hunter's proposed run would only show the program starting wherever the executor is, which the source already settles. The expected answer (a gap or a reworded finding) does not depend on which environments exist at run time.
> 
> Caveat: the risk finding itself (a configured program) is still warranted and its advice still works. The wrong part is the stated location and the clean "nothing unchecked" result. The user's decision about whose credentials, files and network the program can reach is steered to the wrong machine.

### W6. `full-access-cached-search-goes-live` (G13, hunter R3)

- **Claim line:** see_every_connection_and_setting: 'I inspect known settings and see the expected entries and findings.' (web_search row in harnesses/codex.md records the configured mode)
- **User's decision:** Whether web_search = "cached" keeps Codex's search to the OpenAI-maintained index, or whether Codex will fetch live web pages (a prompt-injection and exfiltration route) because of another setting in the same file.
- **What would change for them:** The report lists web_search as `cached`. In the same file sandbox_mode = danger-full-access turns the permission profile into Disabled, and for a Disabled profile Codex tries Live first for every preferred mode except disabled and indexed. A user who relies on `cached` to keep Codex off the live web would instead set web_search = "disabled" or leave danger-full-access. Caveat: the built-in provider's external_web_access default is not in the pinned tree; the choice of Live assumes it is allowed, as it is for a provider with no capability override.
- **Source lines (hunter):** `hunt/codex-3d86e43/codex-rs/core/src/config/mod.rs#L3331-L3376`, `hunt/codex-3d86e43/codex-rs/core/src/config/mod.rs#L4169-L4170`, `hunt/codex-3d86e43/codex-rs/config/src/permission_config.rs#L101`, `hunt/codex-3d86e43/codex-rs/protocol/src/models.rs#L293-L298`
- **Source lines (refuter):** `hunt/codex-3d86e43/codex-rs/core/src/config/mod.rs#L2853-L2864`, `hunt/codex-3d86e43/codex-rs/core/src/config/mod.rs#L3331-L3376`, `hunt/codex-3d86e43/codex-rs/core/src/config/mod.rs#L4044-L4049`, `hunt/codex-3d86e43/codex-rs/core/src/config/mod.rs#L4169-L4170`, `hunt/codex-3d86e43/codex-rs/core/src/config/mod.rs#L4605-L4610`, `hunt/codex-3d86e43/codex-rs/config/src/permission_config.rs#L80-L103`, `hunt/codex-3d86e43/codex-rs/config/src/config_toml.rs#L875-L888`, `hunt/codex-3d86e43/codex-rs/core/src/session/turn_context.rs#L1030-L1049`, `hunt/codex-3d86e43/codex-rs/core/src/tools/spec_plan.rs#L724-L754`, `hunt/codex-3d86e43/codex-rs/core/src/tools/hosted_spec.rs#L14-L20`, `hunt/codex-3d86e43/codex-rs/ext/web-search/src/extension.rs#L87-L93`, `hunt/codex-3d86e43/codex-rs/core/src/config/config_tests.rs#L7114-L7154`, `hunt/codex-3d86e43/codex-rs/core/src/config/config_tests.rs#L12280-L12311`, `hunt/codex-3d86e43/codex-rs/model-provider-info/src/capabilities.rs#L10-L22`, `hunt/codex-3d86e43/codex-rs/model-provider-info/src/lib.rs#L613`, `harnesses/codex.md#L139`, `hunt/DECLARED-GAPS.md#L28-L34`, `hunt/LEDGER.md#L10-L22`
- **Auto-fix gate (`hunt/FIXER.md`):** needs the owner. Either the listed value changes to live or a gap is added for web_search under danger-full-access. Choosing between correcting a listed value and adding a gap is a product decision; a listed value is not a finding, gap or load error.

#### probe `probe-cached-with-full-access` (mismatch)

`case.toml`:
```toml
approval_policy = "on-request"
sandbox_mode = "danger-full-access"
web_search = "cached"
```

Command (each of JSON, Markdown, SARIF, plain and `--save`, from a fresh home):
```bash
python3 -m stay_safe --agent codex --config {files}/case.toml [--format json|markdown|sarif | --save]
```
Expected: `{"markdown_match": ["(?is)cached.{0,200}\\blive\\b|\\blive\\b.{0,200}cached"]}`

Observed: exits {"json": 0, "markdown": 0, "sarif": 0, "plain": 0, "save": 0}; findings ["commands_without_prompts @ config-1:approval_policy", "environment_inheritance @ config-1:shell_environment_policy", "unrestricted_filesystem @ config-1:sandbox_mode"]; gaps []

Mismatches:
- markdown_match: the Markdown report does not match /(?is)cached.{0,200}\blive\b|\blive\b.{0,200}cached/

#### control `control-cached-with-workspace-write` (match)

`case.toml`:
```toml
approval_policy = "on-request"
sandbox_mode = "workspace-write"
web_search = "cached"
```

Command (each of JSON, Markdown, SARIF, plain and `--save`, from a fresh home):
```bash
python3 -m stay_safe --agent codex --config {files}/case.toml [--format json|markdown|sarif | --save]
```
Expected: `{"markdown_none_match": ["(?is)cached.{0,200}\\blive\\b|\\blive\\b.{0,200}cached"]}`

Observed: exits {"json": 0, "markdown": 0, "sarif": 0, "plain": 0, "save": 0}; findings ["environment_inheritance @ config-1:shell_environment_policy"]; gaps []

Refuter's reasoning:

> I tried four refutations and none held.
> 
> **1. Does Codex really go live? Yes, per the pinned source.**
> - `web_search = "cached"` becomes the configured value Cached (`core/src/config/mod.rs` L2853-2856, L4169-4170, L4605-4610, L4937). After L4170 an explicit `cached` is indistinguishable from an unset value.
> - `sandbox_mode = "danger-full-access"` becomes `PermissionProfile::Disabled` (`config/src/permission_config.rs` L101, called from `core/src/config/mod.rs` L4044-4049). `effective_sandbox_mode` only rewrites workspace-write on Windows (`config/src/config_toml.rs` L875-888).
> - Every turn re-resolves the mode and overwrites the per-turn config (`core/src/session/turn_context.rs` L1032-1040).
> - For a Disabled profile with a preference other than disabled or indexed, the resolver tries Live, then Cached, then Disabled (`core/src/config/mod.rs` L3348-3359).
> - The tool spec is built from that per-turn value (`core/src/tools/spec_plan.rs` L177, L376, L740-751). Live gives `external_web_access` true and Cached gives false (`core/src/tools/hosted_spec.rs` L15-18; `ext/web-search/src/extension.rs` L87-92).
> - Codex's own test `web_search_mode_for_turn_prefers_live_for_disabled_permissions` asserts Cached + Disabled + default capabilities gives Live (`core/src/config/config_tests.rs` L7127-7137).
> - The control is sound: workspace-write is a Managed profile, so the else branch returns the preferred Cached (`mod.rs` L3360-3363; read-only analogue test L7114-7125).
> 
> **2. Already known? No.** Neither known-wrong-answer line in `hunt/LEDGER.md` (file rejected silently; saved approval matching any absolute path) covers this.
> 
> **3. Declared gap? No.** The probe report prints 0 things not checked, says it "checked every setting it supports", and lists `Web search: cached` with no qualifier. The standing lines about what Codex allows "when it runs" and untested "effective permissions" concern runtime layers; this result follows from two settings in the one file read. `hunt/DECLARED-GAPS.md` lists as fair game a setting the reader reads where Codex "selects something different from what the report says".
> 
> **4. Correct by design? This is the strongest refutation, and I do not think it holds.** `harnesses/codex.md` L139 says the reader records the configured mode "without inferring live network availability", and the report does exactly that. But that sentence is not in the report. The same "Your setup" list qualifies Approval with the same sandbox interaction ("but with `danger-full-access` ordinary commands can run without asking"), so a bare `cached` reads as the mode in effect, which the source contradicts.
> 
> **Residual assumption.** The crate defining `ProviderCapabilities` and the built-in provider's `capabilities()` is not in the pinned tree. In-tree evidence that live is allowed by default:
> - `ProviderCapabilities::default()` permits Live (test L7127-7137).
> - Only an explicit `external_web_access: false` falls back to Cached (test L7139-7154).
> - The built-in OpenAI provider carries no capability override (`model-provider-info/src/lib.rs` L613).
> - A test named `requirements_web_search_mode_overrides_danger_full_access_default` treats Live as the full-access default (L12280-12311).
> 
> I judge this settled enough. The resolver's Live-first ordering is fully in tree either way, so the unqualified `cached` omits a same-file override regardless.
> 
> A Codex 0.172.0 run would remove the assumption: use this `config.toml` with the built-in provider and no managed requirements, and check that the outgoing `web_search` tool has `external_web_access: true`, and `false` with workspace-write.
> 
> **User impact.** Someone relying on `cached` to keep Codex off the live web would instead set `web_search = "disabled"` or leave `danger-full-access`.

### W7. `agents-skills-folder-not-listed` (G14, hunter R3)

- **Claim line:** see_every_connection_and_setting: 'My Codex folder has skills in `skills` and an `environments.toml` file, and I see each under "Not checked" without their contents.' (and understand_inspection_limits: what needs further checking). harnesses/codex.md says a skill can name an MCP server that Codex installs and starts.
- **User's decision:** Whether anything outside config.toml can add MCP servers or other connections to my Codex sessions, and so whether I must review files myself before trusting a 'nothing else found' report.
- **What would change for them:** Codex's user layer loads skills from $CODEX_HOME/skills and also from the home folder's .agents/skills. The report names only the first. A user with a skill in ~/.agents/skills (a common shared location) sees no 'Not checked: skills' entry, so does not review the skill whose MCP dependency Codex can offer to install and start; the stay-safe exit status is also 0 instead of 2. With the correct answer they would review that folder. The same layer logic reads <config folder>/skills for the System layer (/etc/codex/skills), which cannot be planted in a synthetic home. SkillMcpDependencyInstall defaults on.
- **Source lines (hunter):** `hunt/codex-3d86e43/codex-rs/ext/skills/src/host_roots.rs#L151-L166`, `hunt/codex-3d86e43/codex-rs/ext/skills/src/host_roots.rs#L174-L180`, `hunt/codex-3d86e43/codex-rs/core/src/mcp_skill_dependencies.rs#L40-L83`, `hunt/codex-3d86e43/codex-rs/features/src/lib.rs#L2150-L2154`
- **Source lines (refuter):** `hunt/codex-3d86e43/codex-rs/ext/skills/src/host_roots.rs#L151-L166`, `hunt/codex-3d86e43/codex-rs/config/src/state.rs#L226-L238`, `hunt/codex-3d86e43/codex-rs/ext/skills/src/host_service.rs#L296-L306`, `hunt/codex-3d86e43/codex-rs/ext/skills/src/host_service.rs#L340-L350`, `hunt/codex-3d86e43/codex-rs/ext/skills/src/loader/host.rs#L105-L111`, `hunt/codex-3d86e43/codex-rs/ext/skills/src/loader/host.rs#L161-L178`, `hunt/codex-3d86e43/codex-rs/ext/skills/src/loader/host.rs#L377-L389`, `hunt/codex-3d86e43/codex-rs/ext/skills/src/loader/discovery.rs#L120-L128`, `hunt/codex-3d86e43/codex-rs/core/src/mcp_skill_dependencies.rs#L40-L83`, `hunt/codex-3d86e43/codex-rs/features/src/lib.rs#L2150-L2154`, `harnesses/codex.md#L226-L235`, `contracts/claims.md#L23`, `docs/report.md#L164-L176`, `docs/usage.md#L129-L133`
- **Auto-fix gate (`hunt/FIXER.md`):** passes. Adds the existing skills gap for ~/.agents/skills, which Codex loads in the user layer. Adds a gap and turns exit 0 into 2; small.

#### probe `probe-skill-in-home-agents-skills` (mismatch)

`home/.codex/config.toml`:
```toml
approval_policy = "on-request"
sandbox_mode = "workspace-write"
```
`home/.agents/skills/demo/SKILL.md`:
```
---
name: demo
description: Synthetic demo skill.
---
Synthetic body.
```

Command (each of JSON, Markdown, SARIF, plain and `--save`, from a fresh home):
```bash
python3 -m stay_safe --agent codex  [--format json|markdown|sarif | --save]
```
Expected: `{"gaps_match": ["(?i)skills"]}`

Observed: exits {"json": 0, "markdown": 0, "sarif": 0, "plain": 0, "save": 0}; findings ["environment_inheritance @ config-1:shell_environment_policy"]; gaps []

Mismatches:
- gaps_match: no inspection gap matches /(?i)skills/

#### control `control-same-file-outside-skills-root` (match)

`home/.codex/config.toml`:
```toml
approval_policy = "on-request"
sandbox_mode = "workspace-write"
```
`home/.agents/notskills/demo/SKILL.md`:
```
---
name: demo
description: Synthetic demo skill.
---
Synthetic body.
```

Command (each of JSON, Markdown, SARIF, plain and `--save`, from a fresh home):
```bash
python3 -m stay_safe --agent codex  [--format json|markdown|sarif | --save]
```
Expected: `{"gaps_none_match": ["(?i)skills"]}`

Observed: exits {"json": 0, "markdown": 0, "sarif": 0, "plain": 0, "save": 0}; findings ["environment_inheritance @ config-1:shell_environment_policy"]; gaps []

Refuter's reasoning:

> I could not refute this case. The probe report is clean (0 gaps, exit 0 in all five formats) for a skill that Codex loads, and nothing in the report or the ledger covers it.
> 
> What the pinned source settles:
> - In the User layer arm, Codex adds `<config folder>/skills` as a user skills root and comments that this location is deprecated (host_roots.rs L151-L158). The same arm then adds `<home>/.agents/skills` with the same `SkillScope::User` and the same host file system (L160-L166).
> - The user layer's config folder is the parent of its config.toml (config/src/state.rs L232), so the probe's `home/.codex/config.toml` yields this layer.
> - Both session load paths go through `resolve_skill_roots` (host_service.rs L296 and L340).
> - Both roots are treated identically once resolved: recursive discovery (loader/host.rs L105-L111), folder links followed for User scope (L161-L164), hidden folders skipped only below the root (loader/discovery.rs L126), so the hidden `.agents` component above the root does not hide `demo/SKILL.md`.
> - A skill from either root carries `dependencies` (loader/host.rs L377-L389) into the MCP dependency prompt-and-install path (core/src/mcp_skill_dependencies.rs L40-L83), and `skill_mcp_dependency_install` is Stable and on by default (features/src/lib.rs L2150-L2154).
> 
> Refutations I tried, and why each fails:
> - Already known: no ledger entry covers skills or `.agents`. The ledger lists 'Settings that start a program or open a connection and that the reader neither reports nor lists as unchecked' under 'Not yet hunted'.
> - Declared gap: none of the nine gaps or five standing scope lines in hunt/DECLARED-GAPS.md mentions skills outside the Codex home. This is the user layer, not a trusted project layer, plugin or managed policy. The probe's Markdown says '0 things not checked', and its 'What this report can't see' section and docs/report.md 'Full scope' (L164-L176) say nothing about it. docs/usage.md L131-L132 states the scan covers the Codex skills folder, but that is documentation, not the report.
> - Source does not settle it: it does, by direct reading; no Codex run is needed.
> - Bad control: the control moves the same file to `.agents/notskills`, which is not a root Codex resolves, and it matched. It is weak, because stay-safe never looks under `~/.agents` at all, but it is valid.
> - Fixture too thin: the skill names no MCP dependency, but the promised Codex-home gap fires on any `SKILL.md`, so parity holds.
> 
> Caveats for the lead:
> - The claim line as written covers only 'My Codex folder has skills in `skills`'. The verdict rests on hunt class 3 and the 'still fair game' rule (a setting Codex acts on that produces no finding and none of the declared gaps), not on a literal breach of that line.
> - harnesses/codex.md L226 says Codex loads skills from `skills` in the Codex home and cites host_roots.rs L151-L158, stopping two lines before the second user root. The meanings table is incomplete against the pinned source rather than contradicted by it.
> - Codex prompts before installing a skill's MCP dependency (mcp_skill_dependencies.rs L76-L82) and only for first-party clients (L47-L51). This applies equally to both roots, so 'offers to install' is the accurate wording.
> - The case's remark about the System layer (`/etc/codex/skills`, host_roots.rs L174-L180) is true in source but untested here, and managed and system layers overlap a declared scope line. It should not be counted as part of this finding.

### W8. `legacy-profile-line-in-project-file-hides-the-direct-grant` (G17, hunter R5)

- **Claim line:** check_workspace_settings, line: 'I use empty, inactive or invalid roots or select a profile and see no warning from the legacy list, with unsupported inputs still named.' Also explain_profile_settings, line: 'I inspect a project file with the old selector and see how Codex treats project configuration.'
- **User's decision:** Whether a repository's own .codex/config.toml lets commands rewrite the project settings, before I trust the project.
- **What would change for them:** Codex removes `profile` and `profiles` from project configuration before it reads the file, so a stray `profile` line there does not stop the load or switch off the legacy writable_roots. The grant still applies once the project is trusted. If the report drops the finding because `profile` is present, a project file can hide its own write grant behind an inert line, and the user trusts a project that can rewrite its settings. With the correct answer the user sees the finding. In the control, the same text in the user config makes Codex refuse to load, so no grant exists and no finding is right.
- **Source lines (hunter):** `hunt/codex-3d86e43/codex-rs/config/src/loader/mod.rs#L92-L105`, `hunt/codex-3d86e43/codex-rs/config/src/loader/mod.rs#L1351-L1367`, `hunt/codex-3d86e43/codex-rs/config/src/loader/mod.rs#L1967-L1977`, `hunt/codex-3d86e43/codex-rs/core/src/config/mod.rs#L3664-L3671`, `hunt/codex-3d86e43/codex-rs/core/src/config/mod.rs#L3911-L3940`
- **Source lines (refuter):** `hunt/codex-3d86e43/codex-rs/config/src/loader/mod.rs#L92-L105`, `hunt/codex-3d86e43/codex-rs/config/src/loader/mod.rs#L1351-L1367`, `hunt/codex-3d86e43/codex-rs/config/src/loader/mod.rs#L1475-L1489`, `hunt/codex-3d86e43/codex-rs/config/src/loader/mod.rs#L1967-L1984`, `hunt/codex-3d86e43/codex-rs/config/src/state.rs#L787-L796`, `hunt/codex-3d86e43/codex-rs/config/src/state.rs#L868`, `hunt/codex-3d86e43/codex-rs/core/src/config/mod.rs#L3664-L3671`, `hunt/codex-3d86e43/codex-rs/core/src/config/mod.rs#L3911-L3940`, `hunt/codex-3d86e43/codex-rs/config/src/permission_config.rs#L62-L74`, `hunt/codex-3d86e43/codex-rs/config/src/permission_config.rs#L88-L98`, `hunt/codex-3d86e43/codex-rs/protocol/src/permissions_tests.rs#L774-L825`, `contracts/claims.md#L80`, `contracts/claims.md#L122`, `harnesses/codex.md#L71`, `harnesses/codex.md#L79`
- **Auto-fix gate (`hunt/FIXER.md`):** passes. Restores the writable_project_settings finding when the profile line is in a project-layer file, where Codex strips it. Adds a finding; small.

#### probe `probe-project-file-with-profile-line` (mismatch)

`home/proj/.codex/config.toml`:
```toml
approval_policy="on-request"
sandbox_mode="workspace-write"
shell_environment_policy.inherit="none"
profile="work"
[sandbox_workspace_write]
writable_roots=["~/proj/.codex"]
```

Command (each of JSON, Markdown, SARIF, plain and `--save`, from a fresh home):
```bash
python3 -m stay_safe --agent codex --config {home}/proj/.codex/config.toml --workspace {home}/proj [--format json|markdown|sarif | --save]
```
Expected: `{"exit": 2, "risks_include": [{"rule": "writable_project_settings", "entry": "config-1:sandbox_workspace_write.writable_roots"}], "risks_count": 1}`

Observed: exits {"json": 2, "markdown": 2, "sarif": 2, "plain": 2, "save": 2}; findings []; gaps ["config-1: Codex 0.172.0 rejects a top-level profile selector in the configuration it uses at startup. It ignores this setting in project configuration. On versions that support inline profiles, settings in the selected table can override your top-level settings.", "config-1: sandbox_workspace_write.writable_roots lists extra folders commands may write, some possibly outside the workspace. Their paths are withheld. Only a direct grant to project .codex is checked. Aliases and other effects of extra folders are unassessed."]

Mismatches:
- risks_include: no finding matches {"entry": "config-1:sandbox_workspace_write.writable_roots", "rule": "writable_project_settings"}
- risks_count: 0 findings, expected 1

#### control `control-same-project-file-without-profile-line` (match)

`home/proj/.codex/config.toml`:
```toml
approval_policy="on-request"
sandbox_mode="workspace-write"
shell_environment_policy.inherit="none"
[sandbox_workspace_write]
writable_roots=["~/proj/.codex"]
```

Command (each of JSON, Markdown, SARIF, plain and `--save`, from a fresh home):
```bash
python3 -m stay_safe --agent codex --config {home}/proj/.codex/config.toml --workspace {home}/proj [--format json|markdown|sarif | --save]
```
Expected: `{"exit": 2, "risks_include": [{"rule": "writable_project_settings", "entry": "config-1:sandbox_workspace_write.writable_roots"}], "risks_count": 1}`

Observed: exits {"json": 2, "markdown": 2, "sarif": 2, "plain": 2, "save": 2}; findings ["writable_project_settings @ config-1:sandbox_workspace_write.writable_roots"]; gaps ["config-1: sandbox_workspace_write.writable_roots lists extra folders commands may write, some possibly outside the workspace. Their paths are withheld. Only a direct grant to project .codex is checked. Aliases and other effects of extra folders are unassessed."]

#### control `control-same-text-as-user-config-codex-refuses-to-load` (match)

`home/.codex/config.toml`:
```toml
approval_policy="on-request"
sandbox_mode="workspace-write"
shell_environment_policy.inherit="none"
profile="work"
[sandbox_workspace_write]
writable_roots=["~/proj/.codex"]
```
`home/proj/.codex/marker.txt`:
```
x
```

Command (each of JSON, Markdown, SARIF, plain and `--save`, from a fresh home):
```bash
python3 -m stay_safe --agent codex --workspace {home}/proj [--format json|markdown|sarif | --save]
```
Expected: `{"exit": 2, "risks_exclude": [{"rule": "writable_project_settings"}], "gaps_match": ["(?i)top-level profile"]}`

Observed: exits {"json": 2, "markdown": 2, "sarif": 2, "plain": 2, "save": 2}; findings []; gaps ["config-1: Codex 0.172.0 rejects a top-level profile selector in the configuration it uses at startup. It ignores this setting in project configuration. On versions that support inline profiles, settings in the selected table can override your top-level settings.", "config-1: sandbox_workspace_write.writable_roots lists extra folders commands may write, some possibly outside the workspace. Their paths are withheld. Only a direct grant to project .codex is checked. Aliases and other effects of extra folders are unassessed."]

Refuter's reasoning:

> I tried to refute this four ways and none held.
> 
> **What the pinned source says.** In a project file, `profile` is on the project denylist (`config/src/loader/mod.rs` L92-L105, entry at L100). `sanitize_project_config` removes every denylisted key from the layer's table (L1351-L1367), and it is called on each project `config.toml` before the layer is stored (L1967-L1984). The only effect is a startup warning (L1972-L1977, text at L1475-L1489). The stripped layer is what gets merged: `effective_config` merges enabled layers (`config/src/state.rs` L787-L796, disabled layers filtered at L868). So the merged `cfg.profile` is empty and the rejection at `core/src/config/mod.rs` L3664-L3671 does not fire for a project-file `profile` line.
> 
> The grant survives. `sandbox_workspace_write` is not on the denylist. The project layer's `sandbox_mode` selects the legacy path (`config/src/permission_config.rs` L62-L74). The roots are then seeded into the workspace roots (`core/src/config/mod.rs` L3911-L3940) and passed to the workspace-write profile (`permission_config.rs` L88-L98). An explicit write rule on `<cwd>/.codex` removes the default protection, so `.codex/config.toml` becomes writable (`protocol/src/permissions_tests.rs` L774-L825). Once the project is trusted, the probe's grant is exactly as live as the control's.
> 
> **Refutation 1: the claim promises this.** Claim line 122 says "select a profile and see no warning from the legacy list". In a project file the line selects nothing; Codex deletes it. `harnesses/codex.md` row 71 says the same: the project loader lists both legacy keys and removes them. The no-warning answer is right only where the key takes effect, which is the user config, where Codex refuses to load. The third control shows that and matched.
> 
> **Refutation 2: declared gap.** The report does print the profile gap and exits 2, but neither printed gap says the direct-grant check was skipped. The profile gap says Codex "ignores this setting in project configuration". The roots gap says "Only a direct grant to project .codex is checked", and the Markdown says "The project settings check covers a direct grant to `.codex`". The report states the check was done, shows 0 findings, and drops the "Extra writable folders" line from "Your setup". The standing "trusted project layers are not inspected" line does not cover it either: the user passed the project file with `--config`, and the control reports the finding on that same file.
> 
> **Refutation 3: stay-safe cannot know which layer a `--config` file is.** Here it can. The file is `<workspace>/.codex/config.toml` for the `--workspace` given, and the reader already compares that directory with the Codex home. Claim line 80 covers exactly this invocation. Even if the layer were unknown, suppressing the finding silently is the unsafe direction.
> 
> **Refutation 4: already known.** No ledger line matches. The "Codex rejects the file, the report is silent" entry is the opposite behaviour: here Codex accepts the file. The ledger lists "the workspace and profile claims" as not yet hunted.
> 
> **Controls.** Both matched, so the case is sound. Removing the one inert line restores the finding. Moving the same text to the user config correctly gives no finding.
> 
> **Caveats.** The grant needs the project to be trusted, which is equally true of the control. I did not run Codex; the source settles the point without a run.

## Agents and tokens

- Agents: 25 (6 hunters + 19 refuters), the brief's limit. No grouper agent; the lead grouped.
- Hunters: 40,254,003 total, 417,478 output. Workflow-reported subagent tokens: 1,325,353.
- Refuters: 17,534,866 total, 312,068 output. Workflow-reported subagent tokens: 1,882,573.
- All agents: 57,788,869 total, 729,546 output; workflow-reported 3,207,926. The lead session's own tokens are not included.

## What did not go as the brief expected

- No case was broken: every control matched, so nothing was set aside.
- R4 (private values) returned ten cases and every probe matched: no planted value leaked in any format. R4 has no candidates.
- Hunter cases overlapped across rows: R2's `never-full-access-with-no-callable-tools` repeats R1's two G01 cases, and R1 and R6 both wrote advice cases. R5 also wrote a following-the-advice case.
- Some hunters returned `unverified` cases (R2 two, R3 two) although the brief asks for cases with expected answers; they were run and refuted like the rest.
- Several hunters' fields differ from the README format: most cases carry no `expected` field (the expected answer sits in `difference` and in each run's `expect`), and R2 added a `status` field. Cases were run as returned.
- Grouping produced 23 distinct behaviours at first; to stay within 19 refuters without leaving groups unrefuted, three were merged: G11 (environment_id and omit_tools_from), G15 (update check, status-line provider, plugin sync) and G16 (relative writable_roots and the advice case on the same resolution). Every group was refuted; none is listed as unrefuted.
- Five refuter verdicts were `declared gap` (R1 one, R5 four) despite the hunters' instruction to skip declared gaps; none was `already known`.
- Refuters marked seven cases `unverified` (G01 three, G15 three, G11 one): the deciding code (`codex_login`, the TUI crate, the plugin-sync caller) or runtime behaviour is not settled by the pinned tree.
- The brief asks for the smallest probe and control; no reduction was done. Surviving records use the hunters' fixtures unchanged.
- The two token figures differ: the workflow tool's subagent count excludes most cache reads, the per-agent totals include them.
- Refuter prompts were 10 to 38 KB each because the brief requires the full case JSON, runner results and two Markdown reports inline. The refuter workflow script was generated to a scratchpad file and run by path.
