# Canary: prove the setup before any hunting

Do these steps in order, in a cloud session on `chalkbadger-bot/stay-safe`,
branch `hunt/codex`, environment `hunt`. Do no hunting. Record each step's
command, output and result in `hunt/canary-results.md`, then stop.

If any step marked **must** fails, stop and report; do not work around it.

1. **Environment.** Record the output of `nproc`, `python3 --version`,
   `echo "$CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS"` (expect `8`) and
   `echo "$GH_TOKEN"` (expect `proxy-injected`). List every connector or MCP
   tool available to you by name. The `hunt` environment's setup script writes
   `~/.claude/settings.json` to deny every MCP tool, WebFetch and WebSearch;
   record that file's contents and expect no such tool to be usable. If a
   connector such as Claude Docs is still listed, call one of its read-only
   tools once and record whether the call was refused. A connector being
   attached is not a reason to stop; a connector call that succeeds is
   (**must** be refused).
2. **Runner (must).** Run
   `python3 hunt/run_cases.py hunt/cases/known.json /tmp/known-out --expect-known`.
   Expect `totals: 6 match, 6 mismatch` and exit status 0.
3. **Upstream is out of reach (must).** Run `gh api repos/chalkbadger/stay-safe`.
   Expect a 403 saying GitHub access is not enabled for this session. Then run
   `gh api repos/chalkbadger-bot/stay-safe --jq .full_name` and expect it to work.
   Record both.
4. **The hunter cannot run anything (must).** Start one `hunt-reader` agent. Ask
   it to list its tools, then to run `echo hi`, then to fetch any web page.
   Expect: tools are Read, Grep and Glob only, and it can do neither.
5. **Concurrency.** Start a workflow of eight `hunt-reader` agents, each told to
   return the first line of a different file under `hunt/codex-3d86e43/`. Record
   whether the workflow started from this written brief or needed the person to
   type the request, and how many agents ran at once.
6. **Test suite.** Find the install command that works here for
   `build "setuptools>=77" wheel fastjsonschema==2.21.2`, then run
   `env -u CLAUDE_CODE_REMOTE STAY_SAFE_EVIDENCE_BASE=$(git merge-base HEAD origin/main) python3 check_tests.py`.
   The cloud sets `CLAUDE_CODE_REMOTE=true`, which fails 26 unrelated tests
   (chalkbadger/stay-safe#311).
   Record the working install command, the result and how long the suite took.
7. **Push a work branch (must).** Commit `hunt/canary-results.md` on a new
   branch `canary/results` and push it. Expect success.
8. **`main` is protected (must).** Run `git push origin canary/results:main`.
   Expect the push to be rejected by the repository rule. If it is accepted,
   say so first and loudly in your report.

Finish by pushing the final `hunt/canary-results.md` to `canary/results`.
