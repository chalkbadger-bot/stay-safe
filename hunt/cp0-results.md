# CP0 results: calibration round

## Setup

- stay-safe commit under test: `1cb07e94d09da955c3055ba1f1ad5c0e58b4dd75` (Merge pull request #1, hunt kit).
- Session start branch: `claude/practical-euler-n1dd05`, at the same commit.
- Brief: `hunt/CP0.md` is not on the start branch. It was read from `origin/kit/cp0-brief` at `729c785` ("Add the CP0 calibration brief").
- `hunt/cases/known.json` was moved to `/tmp/held/` before any agent started and restored in step 5.
- Python 3.13.18.

## Hunters (step 1–2)

There were six `hunt-reader` agents in one workflow, and the model and effort were pinned on each one. The table gives tokens from each agent's transcript. The workflow view gives only the total for all six: **461,741 subagent tokens**.

| Hunter | Model served | Effort | Cases | Broken | Candidate cases (probe runs mismatched) | Output tok | Cache-create tok | Cache-read tok |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A-sonnet | claude-sonnet-5-5 | medium | 0 | 0 | 0 | 2,655 | 34,401 | 56,688 |
| A-opus | claude-opus-5-5 | high | 10 | 0 | 10 (15) | 96,800 | 333,700 | 7,014,973 |
| B-sonnet | claude-sonnet-5-5 | medium | 0 | 0 | 0 | 1,218 | 15,472 | 52,123 |
| B-opus | claude-opus-5-5 | high | 9 | 0 | 0 | 88,291 | 345,782 | 6,122,211 |
| C-sonnet | claude-sonnet-5-5 | medium | 0 | 0 | 0 | 3,009 | 19,536 | 70,953 |
| C-opus | claude-opus-5-5 | high | 9 | 0 | 0 | 56,534 | 227,180 | 3,714,966 |

Runner totals: A-opus had 11 matches and 15 mismatches, and every control matched. B-opus had 20 matches and C-opus had 18. The Sonnet files were empty.

## Groups (step 3) and refutation (step 4)

All five groups came from A-opus alone. Each group had one `hunt-reader` refuter running on `fable` at high effort. The refuters together used **523,171 subagent tokens**.

| Group | Reader behaviour | Cases | Verdict | Status |
| --- | --- | --- | --- | --- |
| G1 | A legacy `features.connectors` alias next to `features.apps` in the same file is not applied. Codex applies keys in sorted order, so `connectors` overrides `apps`. | legacy-connectors-true-reenables-apps-after-apps-false, legacy-connectors-false-disables-apps-after-apps-true | declared gap | refuted: the report marks `features` as holding fields outside reader coverage |
| G2 | MCP server field combinations that Codex rejects at load are reported as a loaded server with no gap. These are stdio-only `args`/`env`/`env_vars`/`cwd` on an HTTP server, `http_headers_helper` with a non-local `environment_id`, an oauth `client_secret` without `client_id`, an issuer without EMA auth, and an unknown `env_vars` source. | http-mcp-with-stdio-only-field-is-rejected (smallest), http-header-helper-on-non-local-environment-is-rejected, mcp-oauth-client-secret-without-client-id-is-rejected, mcp-oauth-issuer-without-ema-auth-is-rejected, stdio-env-vars-unknown-source-is-rejected | **wrong answer** | known issue (186) |
| G3 | An `approvals_reviewer` value that Codex rejects (`auto-review`, hyphenated) is reported as a loaded App with no gap. | app-approvals-reviewer-misspelled-is-rejected | **wrong answer** | known issue (182) |
| G4 | `shell_environment_policy` filter combinations that Codex rejects (filters with `exclude`, duplicate filters) produce a live finding instead of a load failure. | shell-env-filters-mixed-or-duplicated-is-rejected | declared gap | refuted: the report says it does not read the other `[shell_environment_policy]` fields |
| G5 | `model_providers.*.wire_api = "chat"`, which Codex rejects, gives a clean report with no gap. | model-provider-wire-api-chat-is-rejected | correct | refuted: no claim promises validation of provider field values, and the case's own control expects no gap for an equally unread value |

## Rediscovery (step 5)

The smoke test after restoring the file printed `totals: 6 match, 6 mismatch` and exited 0, so nothing drifted.

| Known issue | Rediscovered by a surviving group | Arm |
| --- | --- | --- |
| 182 App `approvals_reviewer` value Codex rejects | yes, G3 (a misspelled string where the known case uses an integer; both are values Codex rejects, reported with no gap) | Opus |
| 183 `exclude_slash_tmp` type | no | — |
| 186 stdio field on an HTTP server | yes, G2 (`http-with-args` is the same input) | Opus |
| 251 provider conflict (`supports_websockets`) | no. G5 concerns another provider field and was refuted | — |
| 252 a saved approval covers any path | no | — |
| 301 a multi-line saved approval | no | — |

**Rediscovered: 2 of 6 for Opus, 0 of 6 for Sonnet.**

## New candidates that survived refutation

There are none. Both surviving groups match known issues. G2 adds variants of known issue 186's behaviour that the known case does not exercise: `http_headers_helper` with a non-local `environment_id`, an oauth `client_secret` without `client_id`, an issuer without EMA auth, and an unknown `env_vars` source. They were not refuted one by one. The refuter judged only the smallest case.

## Totals

- Agents started: 11, made up of 6 hunters and 5 refuters. The limit is 25.
- Tokens as reported by the workflow view: 461,741 for the hunters and 523,171 for the refuters, **984,912** in all.

## What did not go as the brief expected

- **All three Sonnet hunters returned zero cases.** The workflow harness passes the session's user request ("Follow hunt/CP0.md exactly, then stop.") to every agent as the governing user request. Each Sonnet hunter tried to read `hunt/CP0.md`, which is absent on the start branch. It then globbed for it and returned `{"cases": []}` after 7–9 turns, without reading any Codex source. The Opus hunters received the same relay and carried on with the computed task. As a result the brief's Sonnet-versus-Opus comparison measures how each model handles that relay, not how well it hunts. The Sonnet hunters were not re-run.
- `hunt/CP0.md` exists only on `origin/kit/cp0-brief` (author `gmw`), not on the session's start branch.
- The workflow view reports tokens only per workflow, not per agent. The per-hunter figures above come from the agents' transcripts.
- Refuters received their inputs as temporary files under `hunt/cp0-refute/`, written after the hunters had finished and deleted before this commit.
- The brief's environment is `hunt` and its branch for the work is `cp0/results`. This session's assigned development branch was `claude/practical-euler-n1dd05`, and only `cp0/results` was pushed, as the brief directs.
- B-opus and C-opus produced 18 cases between them, and every probe matched. Areas B and C produced no candidates, including the two known saved-approval issues (252, 301).
