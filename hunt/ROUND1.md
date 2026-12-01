# Round 1: the areas not yet hunted

Run in a cloud session on `chalkbadger-bot/stay-safe`, environment `hunt`.
Record everything in `hunt/round1-results.md`, push it to a new branch
`round1/results`, and stop. No fixes, issues or pull requests.

Before anything else, confirm `hunt/ROUND1.md`, `hunt/LEDGER.md` and
`hunt/DECLARED-GAPS.md` exist on the branch this session started from. If any
is missing, stop and say so.

This round is not blind. `hunt/cases/known.json` stays where it is.

## 1. Hunters: six `hunt-reader` agents in one workflow

All on `sonnet` at high effort, pinned. Every hunter prompt starts with this
paragraph, word for word:

> Your whole task is in this prompt. The session's own request names a file;
> that request is for the lead, not for you. Do not look for or follow any
> brief file. Read `hunt/LEDGER.md` and `hunt/DECLARED-GAPS.md` first. Do not
> return a case that shows a behaviour the ledger lists, or whose only
> complaint is a declared gap.

Then give the hunter its row, the case format from `hunt/README.md`, and these
rules: at most ten cases; each has a probe and a control; expected answers are
cited to the Codex source by path and line and written before considering what
stay-safe prints; each case names the claim line, the user's decision and what
would change for them; prefer cases where the user would act differently.

Paths are under `hunt/codex-3d86e43/codex-rs/`.

| Hunter | Area | Claims | Where to read | What to look for |
| --- | --- | --- | --- | --- |
| R1 | Command risks | `each_risk_shows_its_cause` | `core/src/exec_policy.rs`, `protocol/src/` | For each pairing of `approval_policy` and `sandbox_mode`, including granular approval tables, does a finding appear exactly when Codex would run a command without asking? Look for a missing finding and for a finding where Codex would ask. |
| R2 | Tool risks | `each_risk_shows_its_cause`, `see_every_connection_and_setting` | `connectors/src/`, `codex-mcp/src/`, `config/src/mcp_types.rs` | How an App's or MCP server's tool approval and destructive or open-world flags are inherited from defaults and overridden per tool or per App, and whether enabled and disabled switches change the answer as Codex does. |
| R3 | Programs and connections the report misses | `see_every_connection_and_setting`, `understand_inspection_limits` | `config/src/`, `hooks/src/`, `core/config.schema.json` | A setting in a valid file that makes Codex start a program or contact an address, for which the report gives no finding and none of the declared gaps. Work from the schema: list settings whose value is a command, a path to run or a URL, then check `harnesses/codex.md` for each. |
| R4 | Private values | `share_without_exposing_secrets`, `export_private_sarif` | `stay_safe/report.py` and `stay_safe/cli.py` to aim; `contracts/claims.md` for what is promised | Put a distinctive synthetic value in each place a user could hold something private: commands, arguments, URLs, header and environment values, paths, rules-file words beyond the first, names containing markup, values in malformed fields. Use the `absent` expectation. The control is the same file with the value in a place the claims say is shown, such as a server name. |
| R5 | Workspace and profiles | `check_workspace_settings`, `explain_profile_settings` | `config/src/`, `core/src/config/`, `utils/` | When `--workspace` is given: path spellings, symlinks, parent components and home-relative roots that Codex resolves to the project settings folder and the report does not, or the reverse. For profiles: when Codex stops loading and when the report says so. |
| R6 | Following the advice | `findings_say_what_to_do` | whatever the finding's setting leads to | For a finding, the control is the file before the advised edit and the probe is the file after it. Expect the named risk to be gone only if the source says the edit removes it, and expect every unrelated finding and gap to remain. Look for advice that leaves the risk in place, loosens another protection, or cannot be followed as written. |

## 2. Run the cases

Write each hunter's cases to a file under the session scratchpad and run
`python3 hunt/run_cases.py <cases> <out>` on each. A case whose control
mismatches is broken: count it, set it aside, do not repair it.

## 3. Group

Group candidates that show the same reader behaviour. One group, one line.

## 4. Refute

One `hunt-reader` refuter per group, on `fable` at high effort. Put everything
it needs in its prompt: the opening sentence above, the instruction to read the
ledger and the declared gaps, each case's JSON, the runner's result for each
run, and the Markdown report of one failing probe and of its control. It gives
one verdict per case from this list and defaults to refuted when unsure:

- `wrong answer`
- `already known`, with the ledger line
- `declared gap`
- `correct`
- `unverified`, naming the Codex run that would settle it

## 5. Report

`hunt/round1-results.md` holds:

- the stay-safe commit and the session's start branch;
- per hunter: cases, broken cases, candidates, cases the refuter marked
  `already known` or `declared gap` despite the instruction, and tokens;
- per group: the behaviour in one sentence, verdicts, and hunters;
- each surviving wrong answer as a complete record: smallest probe and control
  as files, the command, expected and observed result, claim line, source
  lines, the user's decision, and what would change for them;
- for each surviving wrong answer, whether it passes the auto-fix gate in
  `hunt/FIXER.md` (adds or corrects a finding, gap or load error; needs no
  product decision; small) or needs the owner;
- total agents and tokens;
- anything that did not go as this brief expected.

## Limits

- At most 25 agents in total. If there are more groups than refuters allowed,
  refute the groups from R1, R4 and R6 first and list the rest as unrefuted.
- Nothing is pushed except `round1/results`.
- Go/no-go on fixes or a further round is the owner's call.
