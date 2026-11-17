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

If the optional Herdr files are installed, the local `HERDR.md` selects member tabs automatically
for tasks requiring collaboration under those rules inside usable Herdr. User opt-out takes
precedence; other environments use the ordinary workflow. Tabs and live conversations remain open
for continuation.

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
