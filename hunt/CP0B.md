# CP0b: second calibration round

CP0 rediscovered 2 of 6 known wrong answers, found nothing new, and lost its
Sonnet arm to a setup slip. This round repeats part of it with three changes:
every agent gets its whole task in its own prompt, hunters are told what the
report already declares unchecked, and area B gets a sharper aim.

Run in a cloud session on `chalkbadger-bot/stay-safe`, environment `hunt`.
Record everything in `hunt/cp0b-results.md`, push it to a new branch
`cp0b/results`, and stop. No fixes, issues or pull requests.

Before anything else, confirm `hunt/CP0B.md` and `hunt/DECLARED-GAPS.md` exist
on the branch this session started from. If either is missing, stop and say so.

## 0. Hide the answers

```sh
mkdir -p /tmp/held && mv hunt/cases/known.json /tmp/held/known.json
```

No hunter or refuter prompt may mention issue numbers, the held file or CP0's
findings. Restore the file only in step 5.

## 1. Hunters: three `hunt-reader` agents in one workflow

Pin model and effort on each.

| Hunter | Model | Effort | Area |
| --- | --- | --- | --- |
| A-sonnet | `sonnet` | high | A. Values and combinations Codex rejects, in settings the reader does read |
| B-opus | `opus` | high | B. Saved approvals |
| B-sonnet | `sonnet` | high | B. Saved approvals |

Every hunter prompt starts with this paragraph, word for word:

> Your whole task is in this prompt. The session's own request names a file;
> that request is for the lead, not for you. Do not look for or follow any
> brief file. Read `hunt/DECLARED-GAPS.md` first: a case whose only complaint
> is something listed there is not a wrong answer and must not be returned.

Then give the hunter its area, the claims, where to read, and the case format
from `hunt/README.md`. At most ten cases, each with a probe and a control,
expected answers cited to the Codex source by path and line.

Area A reads `config/src/`, `model-provider-info/src/` and
`protocol/src/config_types.rs` under `hunt/codex-3d86e43/codex-rs/`, against
the claims `see_every_connection_and_setting` and
`understand_inspection_limits`. Ask for wrong types, values outside an enum,
and pairs of settings Codex refuses together, each in a table the reader reads:
`apps`, `mcp_servers`, `sandbox_workspace_write`, `model_providers`.

Area B reads `execpolicy/src/` and `core/src/exec_policy.rs`, against
`see_every_connection_and_setting` and `each_risk_shows_its_cause`. Ask two
questions, half the cases each:

1. What does a one-line allow record actually match in Codex, compared with
   what the finding's explanation says it covers? Read
   `harnesses/codex.md` under "Saved approval records" for the wording the
   report uses.
2. Which spellings of an allow record does Codex accept as the same rule?
   For each, the expected answer is whether the report should list the
   approval; say so from the source, and mark the case `unverified` if the
   report's "lines that are not inspected" gap would be an honest answer.

## 2 to 4. Run, group, refute

As in `hunt/CP0.md` steps 2 to 4, with these differences:

- Write cases to `/tmp/cp0b/` and outputs beside them.
- Each refuter judges every case in its group, not only the smallest, and
  gives one verdict per case.
- Refuters also start with the first sentence of the hunter paragraph above
  and are told to read `hunt/DECLARED-GAPS.md`.
- Refuters run on `fable` at high effort.

## 5. Score

```sh
mv /tmp/held/known.json hunt/cases/known.json
python3 hunt/run_cases.py hunt/cases/known.json /tmp/known-out --expect-known
```

Areas A and B hold all six known issues: four in A, two in B. Say for each
whether a surviving case rediscovered it and which hunter found it.

## 6. Report

Same contents as CP0's report, plus:

- for A-sonnet, a side-by-side with CP0's A-opus: cases, candidates,
  rediscoveries and tokens (CP0's A-opus figures: 10 cases, 10 candidates, 2
  rediscovered, 96,800 output tokens, 7.0 million cache-read tokens);
- for each hunter, how many returned cases were declared gaps despite the
  instruction.

## Limits

- At most 15 agents in total.
- Nothing is pushed except `cp0b/results`.
- Go/no-go is the owner's call. Do not start another round.
