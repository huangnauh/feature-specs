# Cross-repository workspace

This coordination repository owns new cross-repository outcomes, shared contracts, delivery order,
and combined acceptance. Member repositories keep their existing locations, Git histories, and
engineering workflows.

## Entry points

- [repositories.json](repositories.json): authoritative member names and local checkout paths;
  relative paths resolve from this workspace root.
- [Feature and evidence index](specs/index.md): routes to existing requirements, current design,
  delivery records, and experiments; it does not repeat their state or results.
- [Core specs workflow](specs/README.md) and [cross-repository rules](specs/cross-repo.md).
- [AGENTS.md](AGENTS.md): context routing and member-rule discovery.

Document this group's repository responsibilities here after inspecting the actual boundaries.
Preserve existing feature ownership and document roles. Choose ownership by the
[ownership rules](specs/cross-repo.md#ownership). Workspace-owned features use
`specs/YYYYMMDD-feature-name/`; member-internal design and evidence stay with the relevant code.

Each member's navigation identifies its responsibility and links to its authoritative delivery
record or owning overall-plan slice. Enter through that route to recover local progress without
copying state into the index. A small member slice does not require another full specs directory.

When entering design from one code repository, default to the current agent continuing locally.
Decide whether other repositories must participate using the
[collaboration rules](specs/cross-repo.md#decide-whether-collaboration-is-needed) before opening or
dispatching member agents.

By default, each participating project advances in one group-managed tab, using accepted specs
to select and complete its authorized work. Reuse this group's agents and keep user-opened
sessions separate. Clarify unclear project responsibilities before
implementing the affected change. See [project-tab autonomy](specs/cross-repo.md#project-tabs-and-autonomous-progress).

For tasks requiring collaboration under those rules, honor an explicit task-level or adopted
group backend choice first. With no explicit choice, a present `PASEO_AGENT_ID` triggers read-only
context verification under optional `PASEO.md`. Verified, usable Paseo context automatically
selects native member agents without another request, before Herdr environment routing.
With no candidate Paseo context or explicit alternative choice, optional `HERDR.md` selects
member tabs automatically inside usable Herdr. User opt-out takes precedence. Unverifiable Paseo
context or an unavailable selected runtime requires reporting the ordinary-workflow fallback.
Missing optional guidance belongs to authorized setup/repair. Development tabs,
agents and workspaces remain available for continuation.

## Start a coordination session

Use Python 3.9+ and a Codex CLI that supports `--cd`, `--add-dir`, and `--sandbox workspace-write`:

```bash
python3 scripts/start_codex.py --dry-run
python3 scripts/start_codex.py
python3 scripts/start_codex.py -- "Use the feature index to locate the current design and delivery slice"
```

The launcher grants the mapped checkouts write access alongside this workspace. Effective access
still depends on the host's permission policy; inspect the resulting session status. Additional
write roots do not load member instructions: read the applicable member guidance for the task.

### Claude Code

Use a current Claude Code version and confirm native `AGENTS.md` support is available and the
entry actually loads; the version number alone is insufficient. Check the effective
instruction-loading policy. Default discovery can prefer a `CLAUDE.md`, `.claude/CLAUDE.md`, or
`CLAUDE.local.md` in the project or its ancestors. Existing `CLAUDE.md` imports of `AGENTS.md` and
valid `CLAUDE.md -> AGENTS.md` symlinks remain supported and are deduplicated; preserve them and
edit the symlink target when updating shared rules. If a mixed project's Claude entry omits the
shared rules, repair its entry or select `claude-md-and-agents-md` in the user's Project
instructions setting. That setting is not honored in project/local settings. See the
[official loading rules](https://code.claude.com/docs/en/memory#agents-md).
If native loading is unavailable, preserve an existing import/symlink entry or establish an
appropriate project entry within the authorized adoption scope before relying on its rules.

From this workspace root, pass each checkout from `repositories.json` as a separate argument:

```bash
claude --add-dir '../service-api' --add-dir '../worker' --add-dir '../deploy'
```

Adapt these example paths to the member map; relative paths resolve from this workspace root.
Update the manual arguments when the map changes and inspect effective access in the session.
Use `/context all` to inspect loaded instruction files. `--add-dir` does not automatically load
an added directory's `AGENTS.md`: the coordinator reads applicable member rules explicitly, and
member sessions follow their local navigation to the relevant group rules and delivery record.

To invoke `/feature-specs`, install the skill in a Claude-discoverable location, such as
`~/.claude/skills/feature-specs/`. An installation under `~/.agents/skills` alone is not a
Claude installation. The generated workspace itself remains independent of the skill's path.

The initializer does not initialize Git, edit member repositories, or migrate existing features.
Initialize a separate Git repository here if this is a new coordination repository. Review and
version the generated files and member navigation through the group's normal process.

## Maintain the group

Update the member map when group membership or checkout locations change, and update affected
navigation links. A member may belong to several groups; its local navigation should list the
relevant groups by topic rather than overwrite one group's route with another.

Use one feature ID across member changes and PRs. Keep release dependencies and combined gates
in the owning coordination plan, link member delivery records, and record the actual source and
configuration combination used for each integration or comparison result.
