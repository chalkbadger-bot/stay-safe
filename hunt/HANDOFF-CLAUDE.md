# Handoff: starting a Claude Code hunt (2026-12-02)

Kept as a record. The kit changes it lists were made in `kit/claude-hunt`; the Codex issue drafts it mentions were filed upstream.

Goal: find wrong answers in stay-safe's Claude Code report, group them into root causes, and deliver fully written bug candidates. Finding only. The owner refines and posts the issues, and fixes run separately.

## State at handoff

- **Codex hunt finished.** Six root causes (two reported, four new), eight issue drafts, and a comment for #254. The list check found no new cause, which meets the stopping rule. See `hunt/ROOT-CAUSES.md`.
- **Upstream** `chalkbadger/stay-safe` main was at `68c6a8f` when last seen; the fork's `main` mirrors it. Recent Claude-side work: hook decision effects (#292) and malformed hook fields (#263), both merged. The upstream tracker can't be read from cloud sessions, so check it locally for newer Claude issues before writing the ledger.
- **Kit on the fork** (`hunt/codex`): `run_cases.py`, `cases/known.json`, `codex-3d86e43/`, `.claude/agents/hunt-reader.md`, `LEDGER.md`, `DECLARED-GAPS.md`, `FIXER.md`, and the round briefs. Everything is Codex-specific except the agent definition.

## Lessons from the Codex hunt

1. A first pass over an area finds new causes; repeats find variants. Count yield as new causes per round.
2. The reference decides how much refuters can settle. With source they settled 19 of 26 cases. Every unverified case was code missing from the pinned tree, or behaviour that needed a live run.
3. Once a cause is known, list its instances and check them by reading. This costs about 0.2M tokens, against about 58M (cache reads included) for a hunter round.
4. The moderate findings came from file layers and from advice, where the user acts. The risk rules themselves gave low-severity errors.
5. Hunters drift: they return declared gaps, overlap each other, and leave out expected answers. The brief must be strict, and refuters should run only on cases with an expected answer.
6. Comparison configs never broke, and planting private values found nothing. Keep the private-values row small.

## What differs for Claude Code

- **The reference is documentation, not source.** `harnesses/claude-code.md` cites a pinned docs mirror (`pleaseai/claude-code-docs` at `cd01e4e`). Docs are silent where source is definite.
  - Refuters must return `unverified` when the docs don't say, never `wrong answer`.
  - Expect a larger unverified share.
- **Live runs are possible.** The repo already records a live run of Claude Code 2.1.333 (`harnesses/claude-code.md`, "Malformed hook fields"). Unverified cases can be settled by a small owner-run batch on a temporary `CLAUDE_CONFIG_DIR` with no login. Hunters can't run them.
- **More file layers:** user, project `.claude/settings.json`, project-local `.claude/settings.local.json`, managed settings, `--settings`, `CLAUDE_CONFIG_DIR`, and cloud sessions. Layer rules gave the moderate Codex finding (W8), so this is the likeliest place for moderate Claude findings.
- **Cloud isolation matters more** (#311). stay-safe's Claude discovery reacts to `CLAUDE_CODE_REMOTE` and reads `.claude/settings.json` in the working folder. A cloud session is itself Claude Code, with its own `.claude/` in the checkout. `run_cases.py` already runs each case in a fresh temp folder with a synthetic `HOME`. The suite command must keep `env -u CLAUDE_CODE_REMOTE`, and cases must also set or unset `CLAUDE_CONFIG_DIR`.
- **Known differences already published:** `harnesses/claude-code.md` "What changed" lists four places where the report and the `cd01e4e` docs differ, plus five other interpretation changes. Seed the ledger with them as already known.

## Kit changes (side branch, then the owner merges as the bot, then confirm, then start the session)

1. **`run_cases.py`:** take the agent from the case (`"agent": "claude"`, default `codex`) instead of hardcoding `--agent codex`. Allow `env` per run: `CLAUDE_CONFIG_DIR` pointing inside `{home}`, and an option to set `CLAUDE_CODE_REMOTE` for cloud-discovery cases. Lay out project files under `{home}/proj/.claude/` with `cwd` set to the project for discovery cases.
2. **Pinned docs:** copy the `cd01e4e` docs pages that `harnesses/claude-code.md` cites into `hunt/claude-code-docs-cd01e4e/`, with their license note, as was done for `codex-3d86e43/`. The hunt environment blocks web access, so hunters can only read what is copied in.
3. **`cases/known-claude.json`:** a smoke test built from closed Claude issues, at least the #263 malformed-field cases (now fixed, so they should match) and the "What changed" items (still reported as differences). Run it first. Every case must match or mismatch as listed.
4. **Ledger and declared gaps:** add a Claude section to `LEDGER.md` (the "What changed" items, plus newer Claude issues from the tracker). Add `DECLARED-GAPS-CLAUDE.md` with the Claude report's own gap and scope wording at the pinned commit, built from `stay_safe/claude.py` and `claude_report.py` (for example `UNKNOWN_EVENT`, `UNREAD_ENABLE`, the local-command scope lines, fields outside reader coverage).
5. **`hunt-reader.md`:** no change needed. The tools are already read-only.

## Round brief outline (`hunt/CLAUDE1.md`)

Four hunters, one per root-cause hypothesis, Sonnet at high effort, at most eight cases each. Refuters (Fable) run only on cases that have an expected answer and aren't declared gaps. Results go to `claude1/results`. No fixes, issues or pull requests.

| Hunter | Hypothesis (from the Codex causes) | Where to look |
| --- | --- | --- |
| C1 | **Layer rules:** a setting means something different, or is ignored, depending on which file holds it (user, project, project-local, managed, `--settings`, cloud), and the report treats every file the same. Example in the docs: `bypassPermissions` and `auto` can't be enabled from project files; `processWrapper` is honoured only in user or managed settings. | Settings precedence, permission-mode pages, `claude.py` scope handling |
| C2 | **Same-file interactions:** one setting changes another's effect. Examples: sandbox with allow rules, a permission mode with `PreToolUse` or `PermissionRequest` hooks, `disableAllHooks` with hooks, `allowedHttpHookUrls` with HTTP hooks. | Sandbox, permissions and hooks pages; `claude_report.py` |
| C3 | **Accepted but not modelled:** the reader accepts a field without a gap but doesn't evaluate it, where Claude Code acts on it. Compare the reader's known fields with the rows in `harnesses/claude-code.md`. | `claude.py` `read`, the meanings table |
| C4 | **Advice for an absent or default value:** advice written for a missing setting, such as a missing `permissions.defaultMode` or `sandbox.enabled`, that loosens what Claude Code does by default, or can't be followed as written. | `claude_report.py` advice text, `findings_say_what_to_do` tests |

Every hunter prompt keeps the Round 1 opening paragraph (the whole task is in the prompt; read the ledger and declared gaps first). It adds: "Expected answers cite the pinned docs by file and heading. If the docs do not settle it, mark the case `unverified` and name the live run that would."

## Cost and stopping rule

- **Budget:** about half of Codex round 1, with 4 hunters instead of 6, no refuters on declared gaps, and refuter prompts that use file references instead of inline reports. Report tokens per agent, both total and output.
- **After round 1:** for each new cause, list its instances and check them by reading (lesson 3). Don't run another hunter round.
- **Stop** when a round, or a list check, finds no new cause, or only low-severity variants.

## Rules that carry over

- Ask before pushing, posting or changing settings; show issue text first.
- Verify hunter claims against the pinned reference and reproduce locally before anything goes upstream; check the tracker for duplicates.
- Treat a leaked private value under SECURITY.md, not as a public issue.
- In the hunt session, decline requests to add repositories.
- Deliverable per cause: a root-cause entry plus an issue draft in the Now / Change / After / Success / Not included template, with a reproduction at a named commit.

## Decisions for the owner before starting

1. Whether the Claude Code report has enough users to justify a hunt now, rather than finishing #312 and #313 first.
2. Whether to allow a small owner-run batch of live Claude Code runs to settle unverified cases.
3. Which docs pages to copy into the kit: only the ones `claude-code.md` cites (smaller), or the whole mirror at `cd01e4e`.
