# Hunt for wrong answers in the Codex and Claude Code reports

This folder exists only on the `hunt/codex` branch of the fork. Nothing here is
part of stay-safe, and nothing here is meant to merge upstream.

| Path | What it is |
| --- | --- |
| `run_cases.py` | Runs cases against the stay-safe in this checkout. The only thing in the hunt that executes anything. |
| `cases/known.json` | Six open Codex issues written as cases. The runner's smoke test. |
| `cases/regression.json` | Probe cases for every wrong answer filed after the Codex and Claude Code rounds. Each probe mismatches until its fix lands. |
| `cases/privacy-claude.json` | Planted private values across the Claude Code report; every run must match. |
| `ROOT-CAUSES.md` | Root causes found by the hunt, their instances and the list checks. |
| `HANDOFF-CLAUDE.md` | The handoff that started the Claude Code hunt. |
| `cases/known-claude.json` | Claude Code smoke test: two published differences (mismatch), the #263 regression and three discovery checks (match). |
| `claude-code-docs-cd01e4e/` | Claude Code docs at the commit `harnesses/claude-code.md` pins, for reading. Filled by `fetch_claude_docs.sh`. |
| `fetch_claude_docs.sh` | Copies the pinned docs pages into the kit; run it where GitHub is reachable. |
| `DECLARED-GAPS-CLAUDE.md` | The Claude Code report's own wording for what it does not check, plus the wording #312 and #313 will change. |
| `CLAUDE1.md` | Claude Code round 1: seven hunters, one per root cause, outcomes only. |
| `../.claude/agents/hunt-claude-reader.md` | The read-only agent type for the Claude Code round. |
| `codex-3d86e43/` | Codex source at the commit `harnesses/codex.md` pins, for reading. Apache-2.0, unmodified. |
| `CANARY.md` | The first session's checklist. It proves the setup before any hunting. |
| `CP0.md` | The calibration round: six hunters on three areas, scored against the known issues. |
| `CP0B.md` | The second calibration round: three hunters on two areas, with the declared gaps given to them. |
| `DECLARED-GAPS.md` | The report's own wording for what it does not check, so hunters aim at silent misses. |
| `LEDGER.md` | What the hunt already knows: known wrong answers, declared gaps, settled verdicts and exhausted areas. Hunters and refuters read it first. |
| `ROUND1.md` | The first real round: six hunters on the areas not yet covered. |
| `FIXER.md` | How a fixer works on one confirmed wrong answer, including the suite command that works in the cloud. |
| `../.claude/agents/hunt-reader.md` | The read-only agent type every hunter, refuter and grouper uses. |

## Run the cases

```sh
python3 hunt/run_cases.py hunt/cases/known.json /tmp/known-out --expect-known
```

Each run gets a fresh temporary home and file folder. The runner starts
`python3 -m stay_safe --agent <agent>` five ways (JSON, Markdown, SARIF, plain,
and `--save`), twice, and never starts Codex or anything a fixture names. It
writes raw outputs and `results.json` to the output folder. With
`--expect-known` it exits 1 unless every known issue still reproduces and every
control matches.

## Regression check

```sh
env -u CLAUDE_CODE_REMOTE python3 hunt/run_cases.py hunt/cases/regression.json /tmp/reg-out --expect-known
env -u CLAUDE_CODE_REMOTE python3 hunt/run_cases.py hunt/cases/privacy-claude.json /tmp/privacy-out
```

With `--expect-known`, the regression run exits 1 and prints `PROBLEM … did
not reproduce` once a fix lands: that case's probe now matches. Confirm the
fix, then move the case's expectation into the fixed set (or drop
`known_issue`) so it guards against a regression. A control that stops
matching means stay-safe changed underneath the case. The privacy run must
show every case matching.

The probes test the outcome each filed issue proposes. W3 and W4 check only
the new gap, since the issue keeps the findings.

## Case format

A cases file is a JSON list. Each case:

```json
{
  "id": "short-kebab-name",
  "class": "one of the hunt classes",
  "claim": "claim id from contracts/claims.md, plus the line tested",
  "decision": "what the user is deciding when they read this part of the report",
  "difference": "what they would do differently with the correct answer, or 'none'",
  "source": ["hunt/codex-3d86e43/path.rs#L10-L20"],
  "runs": [
    {
      "name": "probe-name",
      "role": "probe",
      "files": {"case.toml": "…", "home/.codex/config.toml": "…"},
      "args": ["--config", "{files}/case.toml"],
      "expect": {"exit": 2, "gaps_match": ["field_name"]}
    },
    {"name": "control-name", "role": "control", "files": {}, "args": [], "expect": {}}
  ]
}
```

File names starting with `home/` land in the synthetic home folder; all others
land in the fixture folder that `{files}` names. `{home}` names the home folder.

Optional keys:

| Key | Where | Meaning |
| --- | --- | --- |
| `agent` | case or run | `codex` (default) or `claude`. |
| `env` | run | Extra environment variables, with `{home}` and `{files}` filled in. Only `CLAUDE_CONFIG_DIR`, `CLAUDE_CODE_REMOTE` and `CODEX_HOME` are allowed; nothing else is inherited. |
| `cwd` | run | Working folder for discovery, such as `{home}/proj`. Files `--save` writes there are captured and removed. Default: a fresh empty folder per format. |

`expect` holds what the report should say, written from the Codex source before
the run:

| Key | Meaning |
| --- | --- |
| `exit` | Exit status of every format. |
| `risks_include`, `risks_exclude` | Findings that must or must not be present: `{"rule", "entry"?, "explanation"? (regex), "evidence"? (regex over the finding's `configured_evidence` items)}`. Claude Code findings group hooks per file under one entry, so use `evidence` to name one hook, such as `"^PreToolUse:"`. |
| `risks_count`, `gaps_count` | Exact number of findings or inspection gaps. |
| `gaps_match`, `gaps_none_match` | Regexes that some, or no, inspection gap must match. |
| `markdown_match`, `markdown_none_match` | Regexes over the Markdown report. |
| `absent` | Literal planted values that must appear in no output of any format. |

A `probe` run that mismatches is a candidate wrong answer. A `control` run that
mismatches means the case itself is wrong and must be repaired before it counts.

## Verdicts

Every candidate gets exactly one, after a second reader has tried to refute it:

- **correct**: the report agrees with the pinned source on the point tested.
- **wrong answer**: the report says something the pinned source contradicts, including a clean report where a promised check was skipped.
- **declared gap**: the report says it did not check this.
- **unverified**: the pinned source does not settle it. Name the Codex run that would.

## Hunt classes

1. One setting cancels another in the same file.
2. Saved approvals.
3. A setting Codex reads that the report neither checks nor lists as not checked.
4. A value Codex reads differently from the reader: wrong types, aliases, combinations Codex rejects.
5. Following the advice: apply one finding's suggested edit and run again.
6. Planted private values across every output format.
