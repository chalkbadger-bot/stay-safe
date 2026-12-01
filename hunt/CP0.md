# CP0: calibration round

Purpose: measure, before any real hunting, how many known wrong answers the
hunters rediscover unaided, how many of their candidates survive refutation,
and what each agent costs. No fixes. No issues. No pull requests.

Run this in a cloud session on `chalkbadger-bot/stay-safe`, environment `hunt`.
Record everything in `hunt/cp0-results.md`, push it to a new branch
`cp0/results`, and stop.

## 0. Hide the answers

`hunt/cases/known.json` holds the six known wrong answers. Hunters can read any
file in the checkout, so before starting any agent:

```sh
mkdir -p /tmp/held && mv hunt/cases/known.json /tmp/held/known.json
```

Do not mention issue numbers, the held file or its contents in any hunter or
refuter prompt. Restore the file only in step 5.

## 1. Hunters: six `hunt-reader` agents in one workflow

Three areas, each given to one Sonnet hunter and one Opus hunter with the same
prompt. Pin the model and effort on every agent; do not let them inherit.

| Area | Claims to test | Hunt class | Where to read in `hunt/codex-3d86e43/codex-rs/` |
| --- | --- | --- | --- |
| A. Values and combinations Codex rejects | `see_every_connection_and_setting`, `understand_inspection_limits` | 1 and 4 | `config/src/`, `model-provider-info/src/`, `protocol/src/config_types.rs` |
| B. Saved approvals | `see_every_connection_and_setting`, `each_risk_shows_its_cause` | 2 | `execpolicy/src/`, `core/src/exec_policy.rs` |
| C. Following the advice | `findings_say_what_to_do` | 5 | whatever the finding's setting leads to |

| Role | Agent type | Model | Effort |
| --- | --- | --- | --- |
| Hunter, Sonnet arm | `hunt-reader` | `sonnet` | medium |
| Hunter, Opus arm | `hunt-reader` | `opus` | high |
| Refuter | `hunt-reader` | `fable` | high |

Each hunter returns at most ten cases in the format in `hunt/README.md`, using
a schema so the output is validated. Tell each hunter:

- its area, claims and hunt class from the table;
- to follow the rules in its agent definition, in particular: expected answers
  come from the Codex source and the claim, with path and line cited, and are
  written before considering what stay-safe prints;
- that every case needs a probe and a control, and that for area C the control
  is the report before the advised edit and the probe is the report after it;
- to prefer cases where a wrong answer would change what the user does;
- that it will not see the results.

## 2. Run the cases

Write each hunter's cases to `/tmp/cp0/<area>-<model>.json` and run:

```sh
python3 hunt/run_cases.py /tmp/cp0/<area>-<model>.json /tmp/cp0/out-<area>-<model>
```

A case whose control mismatches is a broken case, not a candidate. Count it and
set it aside; do not repair it.

## 3. Group

A candidate is a probe that mismatched while its control matched. Group
candidates across all six hunters that point at the same reader behaviour: same
setting or record kind, same kind of failed expectation. One group, one line.

## 4. Refute

For each group, start one refuter. Give it the smallest case in the group, the
observed report, and the cited source lines. Ask it to show that the report is
correct, that the report already declares the gap, or that the source does not
settle the expected answer. It answers with one verdict from `hunt/README.md`
and its reasons, and defaults to refuted when unsure.

## 5. Score

Restore the held file and run the smoke test to confirm nothing drifted:

```sh
mv /tmp/held/known.json hunt/cases/known.json
python3 hunt/run_cases.py hunt/cases/known.json /tmp/known-out --expect-known
```

Then, for each of the six known issues, say whether any surviving group
rediscovered it, and which arm (Sonnet, Opus or both) found it. Match on the
behaviour, not on wording.

## 6. Report

`hunt/cp0-results.md` holds:

- the stay-safe commit and the session's start branch;
- per hunter: cases returned, broken cases, candidates, and tokens used as the
  workflow view reports them;
- per group: verdict, which hunters found it, and whether it is a known issue,
  a new candidate, or refuted;
- rediscovery: how many of the six, per arm;
- new candidates that survived refutation, each with its smallest case, control,
  claim line, the user's decision and what would change for them;
- total agents started and total tokens;
- anything that did not go as this brief expected.

## Limits

- At most 25 agents in total. If the groups would need more refuters than that
  allows, refute the groups with the most hunters first and list the rest as
  unrefuted.
- Nothing is pushed except `cp0/results`.
- Go/no-go is the owner's call, not yours. Do not start another round.
