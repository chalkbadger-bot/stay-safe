# What the report already says it does not check

Hunters cannot see reports. This file gives the report's own wording for what
it leaves unchecked, taken from stay-safe at `68c6a8f`. A case whose only
complaint is something below is a **declared gap**, not a wrong answer. Aim at
silent misses: the report prints none of this and still gets the answer wrong.

Inspection gaps (each also makes the run exit 2):

- "Configuration contains fields outside reader coverage; their values were withheld." Printed for top-level sections the reader does not read.
- "features contains fields outside reader coverage; their values were withheld."
- "Unchecked section plugins; its settings were not evaluated."
- "stay-safe doesn't read the other fields under [shell_environment_policy], so it can't tell which variables commands receive."
- "Model-provider command-backed authentication is outside reader coverage."
- "projects contains N recognized trusted declarations; project settings were not inspected."
- "sandbox_workspace_write.writable_roots lists extra folders commands may write … The folders' other effects were not assessed."
- "Codex 0.172.0 rejects a top-level profile selector …" for `profile` and `[profiles.*]`.
- "Rules contain lines that are not inspected." Printed for any rules-file line that is not a one-line `prefix_rule(pattern=[…], decision="allow")`.

Standing scope lines printed on every report:

- Selected files are independent snapshots; other rules files are not read or merged.
- Rules inspection lists one-line allow records; their syntax context and current effect are not checked, and other lines, including prompt and forbidden rules that may override one, make the check incomplete.
- CLI flags, profile selection, trusted project layers, managed policies and runtime overrides are not inspected.
- Connection reachability, authentication, active tools and effective permissions are not tested.
- Account, endpoint, environment, saved-approval command and other command and argument values are withheld.

What is still fair game:

- A setting the reader does read, where Codex accepts, rejects or selects something different from what the report says.
- A setting Codex acts on that produces no finding and none of the gaps above.
- A finding whose text says something the pinned source contradicts.
- Advice that, once followed, leaves the named risk in place while the finding disappears.
- A planted private value that appears in any output.
