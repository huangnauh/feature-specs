# Cross-repository workspace setup and repair

Use this mode when a user requests a repository-group workflow, shared feature ownership, or
navigation repair. For ordinary delivery under an existing group workflow, follow that workflow
directly. This reference adds repository coordination to the core specs rules; it does not create
a separate skill or require a coordination repository for every change spanning two repositories.

## Inspect and choose the boundary

Read participating repositories' applicable guidance and existing workflow entry points. Identify
the group, checkout locations, repository responsibilities, existing feature owners, and local
navigation conventions. Check working changes before editing existing guidance.

A recurring repository group can use its own coordination repository. Existing code repositories
keep their locations and histories. Choose each feature's owner by its
[requirements and delivery responsibilities](../assets/optional/cross-repo/specs/cross-repo.md#ownership).
Reading other repositories or adding small supporting documentation or SQL changes does not
automatically require workspace specs; the leading repository can own the feature and link those
materials. New group membership does not imply permission
to deploy, change external systems, commit, push, or move existing checkouts.

For entry from a single code repository, apply the
[collaboration decision](../assets/optional/cross-repo/specs/cross-repo.md#decide-whether-collaboration-is-needed)
before opening or dispatching member agents. Default to the current agent continuing locally;
group membership, read-only dependencies and small supporting edits do not automatically require
other agents. This decision precedes Paseo/Herdr dispatch through environment selection.

## Initialize the coordination files

From this skill directory, preview the requested group:

```bash
python3 scripts/init_feature_specs.py /path/to/group-workspace --cross-repo \
  --repo api=../service-api --repo worker=../worker --repo deploy=../deploy --dry-run

python3 scripts/init_feature_specs.py /path/to/group-workspace --cross-repo \
  --repo api=../service-api --repo worker=../worker --repo deploy=../deploy
```

`NAME` is a local repository identifier, not a required directory name. `PATH` may be absolute or
relative to the coordination root, not the invoking shell directory. Member directories must
already exist and contain a `.git` directory or worktree pointer file, and cannot be the
coordination root itself. The coordination root may
be absent; dry-run does not create it. At least one member is required; the initializer imposes
no fixed group size.

The optional mode installs the core `specs/README.md` and three feature templates, plus:

- `repositories.json`: member names mapped to normalized relative checkout paths;
- root `README.md` and `AGENTS.md`: group entry points and context routing;
- `specs/index.md`: feature and evidence discovery;
- `specs/cross-repo.md`: group-level ownership and combined-verification rules;
- `scripts/start_codex.py`: standalone launcher driven by the member map.

When Paseo is explicitly chosen or automatically selected from verified session context during
authorized group setup, add `--paseo` and follow [Paseo adoption](paseo.md) for native member
agents. With no explicit task/group choice, a present `PASEO_AGENT_ID` calls for read-only
verification there; verified, usable Paseo context selects it before Herdr without another
request. The flag installs `PASEO.md`. Both optional modes may be installed with `--herdr --paseo`.
With neither an explicit alternative choice nor candidate Paseo context, during authorized group
setup inside usable Herdr, add `--herdr` unless the user opts out; it is also available on explicit request. Follow
[Herdr adoption](herdr.md) for environment selection, agent-specific preparation, live session
reuse and the tab-retention contract. The initializer itself retains explicit flags and does not
control either backend or change its output based on the invoking environment.

The initializer validates members and checks all target conflicts before writing. Matching files
are unchanged; differing files or file/directory conflicts stop initialization. It does not edit
member files, run Git operations, or infer/migrate existing feature ownership. On an established,
adapted workspace, inspect and apply the specific repair instead of treating initialization as
an overwrite or synchronization command.

After initialization, complete the requested adoption:

1. Adapt generated prose to the established documentation language, or the user's language when
   no convention exists. English bundled assets remain the reusable semantic source.
2. Document this group's actual responsibilities and configuration/contract owners. Keep business,
   deployment, and toolchain details in the group or relevant member, not in this skill.
3. Inspect and register relevant existing features and experiments in `specs/index.md`. Preserve
   authoritative paths and document roles; indexes only route links and ownership.
4. Connect member-local navigation as below. Do not initialize a full member specs workflow merely
   to create a navigation page.
5. If creating a new coordination Git repository is part of the request, initialize it after
   inspecting the target. Do not create commits or remotes merely because files were generated.

For Claude Code adoption, check that native `AGENTS.md` support is available and the entry
actually loads; a new version alone does not establish availability. Check the actual
instruction-loading policy. Default discovery can prefer project/ancestor `CLAUDE.md`,
`.claude/CLAUDE.md` or `CLAUDE.local.md`. Preserve existing imports and valid
`CLAUDE.md -> AGENTS.md` symlinks; both remain supported and are deduplicated. Edit the target of
a symlink, preserving the link. If the effective Claude entry omits shared rules, repair that
entry within the authorized scope or use the user's `claude-md-and-agents-md` Project instructions
setting; project/local settings cannot set this policy. Confirm loaded context with `/context all`.
See [Claude's instruction-file contract](https://code.claude.com/docs/en/memory#agents-md).
No wrapper file is generated by this initializer.
When native loading is unavailable, preserve an existing import/symlink or establish a project
entry within the authorized adoption scope. Report missing loading rather than assume the rules
were supplied. Do not force host feature flags to make a probe pass.

Skill discovery is separate: `/feature-specs` requires a Claude installation, for example
`~/.claude/skills/feature-specs/`. A Codex installation under `~/.agents/skills` alone does not
establish Claude discovery. See [skill locations](https://code.claude.com/docs/en/skills#choose-where-skills-load).

## Connect members and overlapping groups

Use an existing local index when suitable, or a small page such as `docs/cross-repo.md`. Check that
the chosen navigation file can be versioned; keep local-only workflow files and ignore rules in
their existing roles. Read a member's guidance before editing it, preserve its unrelated text,
and add a short route rather than paste the whole group workflow into `AGENTS.md`.

For example, adapt this instruction to the actual local navigation path:

```markdown
For cross-repository work, start at docs/cross-repo.md, locate the authoritative feature owner,
and read the relevant current contract and delivery slice. Read other repositories' applicable
guidance before working there; load historical experiments and raw outputs through evidence links.
Read instructions applicable to the current agent and target path, respecting scope, overrides
and imports; directory access alone does not load the group's rules.
Before opening or dispatching other member agents, follow the group's collaboration decision;
entry from one code repository defaults to the current agent continuing locally unless evidence
establishes acceptance-critical changes elsewhere or the user explicitly requests collaboration.
Within the authorized scope, follow the group's project-tab autonomy rules to advance this
project's accepted specs; clarify unclear project responsibilities before implementation.
Honor an explicit task backend choice before this group's default. With no explicit choice,
a present PASEO_AGENT_ID calls for read-only verification under installed PASEO.md; verified,
usable Paseo context selects it automatically before Herdr without another request. Unverifiable
Paseo context requires reporting the ordinary-workflow fallback. With no candidate Paseo context
or explicit alternative choice, follow HERDR.md's environment-selection rule when installed.
Missing optional guidance belongs to authorized setup/repair, not routine reinitialization.
```

Each relevant local entry records the feature, this member's responsibility, its authoritative
delivery record (or the overall plan's member-specific slice), and the overall feature link.
Recover the current slice, blockers and effective verification from that record. A simple
contribution does not require another complete local spec/design/plan set. Preserve filenames
such as a member's design-oriented plan.md and delivery-oriented tasks.md.

For example, adapt this navigation shape without adding progress columns:

```text
Feature | This repository's responsibility | Member delivery record / owning overall slice | Overall feature
```

The local page identifies relevant topics, coordination groups, and authoritative links. A shared
repository may belong to multiple groups: extend the same page by topic, preserving other group
routes. Each feature still has one authoritative owner. Existing features remain in place unless
the user requests an ownership migration; an intentional migration updates both old and new routes.
Check that the member's effective agent entry reaches this local navigation and the relevant
group rules. For Claude, native discovery, an existing import and an existing symlink are valid
entry paths; do not assume adding the group with `--add-dir` makes its `AGENTS.md` load.

## Use the generated workspace

From the coordination repository:

```bash
python3 scripts/start_codex.py --dry-run
python3 scripts/start_codex.py
python3 scripts/start_codex.py -- "Locate the active feature through specs/index.md and continue its current slice"
```

The launcher uses the coordination root as `--cd` and grants members `--add-dir` under
`workspace-write`. Effective permissions remain subject to the host policy. Directory authorization
does not cause every member's guidance to be loaded; routing must explicitly read the relevant
root and target-path instructions. The generated files and launcher are project-local and do not
depend on this skill's installation path at runtime.

For Claude Code, run from the same coordination root and add each member separately:

```bash
claude --add-dir '../service-api' --add-dir '../worker' --add-dir '../deploy'
```

Replace the example arguments with `repositories.json` paths and maintain them when membership
changes. Relative paths resolve from the coordination root. Check actual directory access and
loaded context separately; explicitly read applicable member instructions and follow member
navigation back to group rules. Existing valid imports and symlinks need no migration. The
initializer and Codex launcher retain their existing output and behavior.

For a user-requested Herdr workflow evaluation, see the bounded
[Herdr tab exploration](../explorations/20261116-herdr-cross-repo-tabs.md) for executed evidence,
the tested coordination layout, and unresolved runtime-context limits. This is development-side
evidence, not an installed runtime requirement or an automatic multi-agent mode.

Keep shared launch defaults in the group and machine-specific agent preparation in the host
profile described by [Herdr adoption](herdr.md). With Herdr, run
the requested setup in the target tab's interactive shell and confirm it completed before
starting that agent; a separate child shell cannot update the target shell's environment.
Do not apply one agent's setup to another kind. The development-side
[local bootstrap follow-up](../explorations/20261116-herdr-agent-proxy-bootstrap.md) records this
user's Codex/Claude preparation choices and their executed scope; they are not universal defaults.

## Ownership, conclusions, and evidence

The installed `specs/cross-repo.md` is the project-facing coordination contract. For workspace-owned
features, overall requirements, shared contracts, combined delivery, and integration results belong to the owning
workspace feature. Member-internal designs, experiments, local delivery, and raw comparison
artifacts stay with their code and are referenced, not copied into a second state board.

Its [project-tab autonomy rules](../assets/optional/cross-repo/specs/cross-repo.md#project-tabs-and-autonomous-progress)
default to one advancing tab per participating project and let accepted specs drive authorized
work without per-task dispatch. During adoption, make project responsibilities clear in the existing feature
documents. Resolve ambiguous responsibility through discussion before the affected implementation;
do not add a separate task-claim board or infer the implementing project from the specs location.

When an experiment concludes, write its consequential finding and scope into its owning current
design or long-lived contract; keep historical evidence traceable. Record combined evidence with
the actual participating source revisions and dirty scope, configuration/runtime/input identity,
and executed/unexecuted boundaries. Comparisons additionally identify frozen datasets/cases,
expectations, scoring rules, engine/model/prompt parameters as applicable, and controlled variables.

## Verify and maintain the adoption

Check the member map and launcher preview, generated and member navigation links, preservation of
existing guidance, and the single-owner chain from index to current conclusion and execution
evidence. Distinguish initialization/launcher checks from actual integration or deployment evidence.

Update the map and affected links when membership or checkout locations change. Localized and
adapted guidance becomes project-owned; skill updates supply reviewed changes, not automatic
overwrites. Group-specific features, names, runtime contracts, and old execution results do not
belong in the reusable assets.
