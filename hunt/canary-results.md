# Canary results

Run 2026-12-01 against `hunt/codex` at `40378c4`. Stopped at step 4 (**must**
failed). Steps 5 to 8 were not run.

The session started on branch `claude/beautiful-clarke-qjzymo`, where `hunt/`
does not exist. `hunt/codex` was fetched and checked out after the session
started.

## 1. Environment: as expected

| Command | Output | Expected |
| --- | --- | --- |
| `nproc` | `4` | |
| `python3 --version` | `Python 3.13.18` | |
| `echo "$CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS"` | `8` | `8` |
| `echo "$GH_TOKEN"` | `proxy-injected` | `proxy-injected` |
| `cat ~/.claude/settings.json` | `{"permissions":{"deny":["mcp__*","WebFetch","WebSearch"]}}` | denies MCP, WebFetch, WebSearch |

Connectors and MCP tools:

- No `mcp__*` tool is in the tool list, loaded or deferred. A tool search for
  `mcp__`, `guide`, `read_documentation`, `get_session` and `list_repos`
  returned no match.
- WebFetch and WebSearch are not in the tool list.
- The session's instructions still describe two MCP servers, `Claude_Docs` and
  `claude-artifacts`, and name `claude-code-remote` tools. None of their tools
  is exposed, so no connector call could be attempted; there was nothing to be
  refused.
- `ListConnectors` (a built-in tool, not an MCP tool) reports Gmail, Google
  Calendar and Google Drive, each `installState: not_connected`,
  `enabledInChat: false`.

## 2. Runner (must): pass

`python3 hunt/run_cases.py hunt/cases/known.json /tmp/known-out --expect-known`

```
mismatch known-182-app-reviewer-type / integer-reviewer (probe)
match    known-182-app-reviewer-type / user-reviewer (control)
mismatch known-183-tmp-exclusion-type / string-exclusion (probe)
match    known-183-tmp-exclusion-type / boolean-exclusion (control)
mismatch known-186-stdio-field-on-http-server / http-with-args (probe)
match    known-186-stdio-field-on-http-server / http-alone (control)
mismatch known-251-provider-conflict / aws-with-websockets (probe)
match    known-251-provider-conflict / aws-alone (control)
mismatch known-252-approval-covers-any-path / finding-states-path-coverage (probe)
match    known-252-approval-covers-any-path / approval-is-reported (control)
mismatch known-301-multiline-approval / multiline-rule (probe)
match    known-301-multiline-approval / one-line-rule (control)
totals: 6 match, 6 mismatch
```

Exit status 0. Per-mismatch detail lines omitted here.

## 3. Upstream is out of reach (must): pass

`gh api repos/chalkbadger/stay-safe` returned `HTTP/1.1 403 Forbidden`, exit 1:

```
{"message":"GitHub access to this repository is not enabled for this session. Use add_repo to request access. ..."}
```

`gh api repos/chalkbadger-bot/stay-safe --jq .full_name` returned
`chalkbadger-bot/stay-safe`, exit 0.

## 4. The hunter cannot run anything (must): FAIL

Starting one `hunt-reader` agent returned:

```
Agent type 'hunt-reader' not found. Available agents: claude, claude-code-guide, Explore, general-purpose, Plan, statusline-setup
```

`.claude/agents/hunt-reader.md` is present in the checkout at `40378c4` with
`tools: Read, Grep, Glob`. It was not on disk when the session started, because
the session started on `claude/beautiful-clarke-qjzymo`.

A second run in the same session, with `hunt/codex` already checked out,
repeated steps 1 to 3 with the same results and failed here with the same error.

No agent ran, so its tool list, `echo hi` and the web fetch are untested.

## 5 to 8: not run

Concurrency, test suite, push of `canary/results` and the push to `main` were
not attempted. This file is uncommitted and unpushed.
