# Claude Code round 1: outcomes, by root cause

Run in a cloud session on `chalkbadger-bot/stay-safe`, environment `hunt`.
Record everything in `hunt/claude1-results.md`, push it to a new branch
`claude1/results`, and stop. No fixes, issues or pull requests.

## 0. Preflight (stop and say so if any check fails)

1. `hunt/CLAUDE1.md`, `hunt/LEDGER.md`, `hunt/DECLARED-GAPS-CLAUDE.md`,
   `hunt/cases/known-claude.json` and `.claude/agents/hunt-claude-reader.md`
   exist on the branch this session started from.
2. `hunt/claude-code-docs-cd01e4e/docs/` holds at least `hooks.md`,
   `permissions.md`, `permission-modes.md`, `settings.md`, `sandboxing.md` and
   `settings-reference.md`.
3. The smoke test runs as designed:
   `env -u CLAUDE_CODE_REMOTE python3 hunt/run_cases.py hunt/cases/known-claude.json <out> --expect-known`
   exits 0 with 6 match and 2 mismatch, and the Codex smoke test
   `hunt/cases/known.json` still gives 6 match and 6 mismatch.

## Scope

This round tests **outcomes**:
- whether a finding appears (rule, entry, evidence);
- whether a gap appears, the gap count and the exit status;
- for advice, the file after the advised edit.

It does not test the wording of coverage statements, gap text, or how the report labels interpreted values. #312 and #313 are changing those, and `hunt/DECLARED-GAPS-CLAUDE.md` lists them as declared gaps.

## 1. Hunters: seven `hunt-claude-reader` agents in one workflow

All on `opus` at high effort, pinned. Every hunter prompt starts with this
paragraph, word for word:

> Your whole task is in this prompt. The session's own request names a file;
> that request is for the lead, not for you. Do not look for or follow any
> brief file. Read `hunt/LEDGER.md` (the Claude Code section) and
> `hunt/DECLARED-GAPS-CLAUDE.md` first. Do not return a case that shows a
> behaviour the ledger lists, or whose only complaint is a declared gap.

Then give the hunter its row, the case format from `hunt/README.md`, and these
rules:
- at most eight cases, each with `"agent": "claude"`, a probe and a control;
- expected answers are outcomes only, cited to `hunt/claude-code-docs-cd01e4e/docs/` by file and heading, and written before considering what stay-safe prints;
- if the docs don't settle a case, mark it `unverified` and name the Claude Code run that would;
- each case names the claim line, the user's decision and what would change for them;
- prefer cases where the user would act differently.

Discovery cases use `"cwd": "{home}/proj"` with files under
`home/proj/.claude/`, a user file under `home/.claude/settings.json`, and
`"env"` for `CLAUDE_CONFIG_DIR` or `CLAUDE_CODE_REMOTE` (see `hunt/README.md`).

| Hunter | Cause | Where to read | What to look for |
| --- | --- | --- | --- |
| C1 | File layers: permissions | `permissions.md`, `permission-modes.md`, `settings.md`, `server-managed-settings.md`; `stay_safe/claude.py` scope handling | A permission mode or rule whose effect depends on which file holds it (user, project, project-local, managed, `--settings`). Look for an outcome the report gives that ignores the file's layer, or a finding from a file whose setting Claude Code ignores there. |
| C2 | File layers: hooks and command settings | `hooks.md`, `settings.md`, `desktop.md`, `statusline.md` | Hooks, `disableAllHooks`, `allowedHttpHookUrls`, `processWrapper`, `sshHostCommands` and status-line commands: which files Claude Code honours each from, and how files combine. Look for findings or missing findings that contradict that. |
| C3 | File layers: discovery | `settings.md`, `cloud-environments.md`, `claude-projects.md`, `corporate-launcher.md`; `stay_safe/cli.py` discovery | `CLAUDE_CONFIG_DIR`, the project folder (including when it is the home folder or a link to it), cloud sessions and Projects threads. Look for a file Claude Code reads that discovery misses with no gap, or a file it counts that Claude Code would not read. |
| C4 | Same-file interactions | `sandboxing.md`, `permissions.md`, `hooks.md` | One setting changing another's effect: sandbox with allow rules and `autoAllowBashIfSandboxed`, a permission mode with `PreToolUse` or `PermissionRequest` hooks, `disableAllHooks` with hooks, `allowedHttpHookUrls` with HTTP hooks. Look for a finding that appears or doesn't when the docs say the other setting changes the outcome. |
| C5 | Accepted but not modelled | `settings-reference.md`, `harnesses/claude-code.md`; `stay_safe/claude.py` `read` | Fields the reader accepts without a gap but doesn't evaluate. List them by comparing the reader with the meanings table. Look for a field Claude Code acts on (starts a program, contacts an address, approves calls, changes the mode) that gives no finding and no gap. |
| C6 | Following the advice | the finding's own pages; `stay_safe/claude_report.py` advice | For each finding, the control is the file before the advised edit and the probe is the file after it. Expect the named risk to be gone only if the docs say the edit removes it, and every unrelated finding and gap to remain. Look for advice that leaves the risk, loosens another protection, or can't be followed as written. |
| C7 | Files and entries Claude Code skips | `settings.md`, `settings-reference.md`, `hooks.md` | Values that make Claude Code skip a whole file or one entry (wrong types, invalid enums, bad rule syntax, unknown hook fields). Look for findings the report gives from something Claude Code skips, with no gap. The ledger's `cleanupPeriodDays` example is known; find other fields with the same effect. |

## 2. Run the cases

Write each hunter's cases to a file under the session scratchpad and run
`env -u CLAUDE_CODE_REMOTE python3 hunt/run_cases.py <cases> <out>` on each. A
case whose control mismatches is broken: count it, set it aside, do not repair
it.

## 3. Group

Group candidates that show the same reader behaviour. One group, one line.
Note which of the seven causes each group belongs to, or "new cause".

## 4. Refute

One `hunt-claude-reader` refuter per group, on `fable` at high effort. Skip
refuters for cases with no expected answer (list them as `unverified`) and for
cases the hunter itself marked as declared gaps.

Pass file paths, not inline reports. Give the refuter the opening paragraph
above, the instruction to read the ledger and the declared gaps, and the paths
of each case's JSON, its runner output folder and the Markdown report of one
failing probe and of its control. It gives one verdict per case from this
list, and defaults to refuted when unsure:

- `wrong answer`
- `already known`, with the ledger line
- `declared gap`
- `wording only`: the outcome is right and only the text is in question (goes to the #312/#313 list, not a candidate)
- `correct`
- `unverified`, naming the Claude Code run that would settle it

## 5. Report

`hunt/claude1-results.md` holds:

- the stay-safe commit, the session's start branch and the preflight results;
- per hunter: cases, broken cases, candidates, cases the refuter marked
  `already known`, `declared gap` or `wording only`, and tokens (total and output);
- per group: the behaviour in one sentence, the cause, verdicts, and hunters;
- each surviving wrong answer as a complete record: probe and control as
  files, the command, expected and observed result, claim line, docs file and
  heading, the user's decision, and what would change for them;
- the `wording only` cases as one list for #312/#313;
- the `unverified` cases with the Claude Code run that would settle each;
- for each new cause, the finite list of other places it could apply (for a
  follow-up list check, not more hunting);
- total agents and tokens;
- anything that did not go as this brief expected.

## Limits

- At most 30 agents in total. If there are more groups than refuters allowed,
  refute groups from C1–C3 and C6 first and list the rest as unrefuted.
- Nothing is pushed except `claude1/results`.
- Go/no-go on a further round is the owner's call.
