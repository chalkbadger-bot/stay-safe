# Fixing one confirmed wrong answer

A fixer works on one root cause that passed the auto-fix gate. It gets the
cause's record: issue link, smallest fixture, control, claim line and the
pinned Codex source lines. It ends by pushing one branch to the fork. It does
not open pull requests; this session cannot reach the upstream repository.

## Branch

Cut the fix branch from the mirror of upstream, never from the branch this
session started on, so the fix carries none of the hunt kit:

```sh
git fetch origin main
git switch -c fix/<issue-number>-<short-name> origin/main
```

`hunt/` and `.claude/` must not appear in `git diff origin/main...HEAD`.

## Order of work

Follow the repository's own rules in `AGENTS.md` and `CONTRIBUTING.md`. In short:

1. Read the originating issue's text as given in the record. If the fix needs a
   decision the issue does not settle, stop and say what needs settling.
2. Write the regression test first, in the folder of the claim it supports, and
   add its line to `contracts/claims.md`. Expected results come from the pinned
   Codex source, not from stay-safe's output.
3. Run the new test on the unchanged code. It must fail because the behaviour
   is missing, not because of a setup error. Keep the output.
4. Make the smallest change that fixes the cause. No comments or docstrings in
   Python files.
5. Run the new test again, then the whole suite. Keep both outputs.
6. Commit with messages that say what a reader of the report now sees.
7. Push the fix branch and stop.

## Running the suite here

Cloud sessions set `CLAUDE_CODE_REMOTE=true`, which makes 26 unrelated tests
fail (chalkbadger/stay-safe#311). Until that is fixed, always run:

```sh
python3 -m pip install build "setuptools>=77" wheel fastjsonschema==2.21.2
env -u CLAUDE_CODE_REMOTE STAY_SAFE_EVIDENCE_BASE=$(git merge-base HEAD origin/main) python3 check_tests.py
```

A suite result obtained without `env -u CLAUDE_CODE_REMOTE` is not evidence.

## What to hand back

Write `FIX-RECORD.md` at the top of your final message, not in the repository:

- the branch name and its head commit;
- the failing-before and passing-after output of the new test;
- the suite's last three lines;
- every existing test or expected result you changed, and why. Changing none is
  the normal case. If an existing test encoded the wrong answer, say which
  failure its earlier evidence missed;
- anything you could not check.

## Limits

- Never push to `main` or `hunt/codex`. Both are protected; a rejected push is
  not something to work around.
- Never ask to add another repository to the session.
- A fix that removes a finding or gap, or turns exit status 2 into 0, is outside
  the gate. Stop and report instead of making it.
