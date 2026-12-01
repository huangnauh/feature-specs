# Feature Specs

An agent skill for **evidence-driven feature delivery**: keep requirements, technical design,
delivery progress, and execution evidence as separate fact sources—without forcing documentation
onto simple changes.

Use it to initialize or repair a project-local `specs/` workflow, restructure `spec.md` /
`design.md` / `plan.md` for a nontrivial tracked feature, or restore the exploration-to-delivery
boundary when a spike has expanded into implementation.

The same skill also supports optional coordination workspaces for repository groups, including
member navigation and combined evidence. Group-specific contracts and history stay in the group.

## When to use

| Use | Do not use |
| --- | --- |
| Workflow adoption or repair | Routine implementation under an established workflow |
| Material requirement or design changes | Local bug fixes, tests, progress reporting |
| Explicit feature-spec requests | Verification that already has a project path |
| Spike exit / delivery promotion boundaries | One-off reversible `Code → Verify` changes |
| Repository-group setup or ownership/navigation repair | Routine cross-repository work under an established group workflow |

Once a project-local specs workflow exists, follow it directly for day-to-day work. Do not
initialize `specs/` merely because this skill is available.

## Core idea

Smallest workflow that fits the risk:

| Workflow | When |
| --- | --- |
| `Code → Verify` | Clear, local, reversible change |
| `Design → Plan → Code → Verify` | Key assumptions already have evidence |
| `Explore → Draft Design → Spike → Findings → Revise Design` | A material unknown can invalidate the approach |
| `Spike → Retrospective Design → Review → Reimplementation` | Code is the cheapest way to discover the design |

Read-only reviews default to findings in the conversation, without creating specs, explorations,
or report files. Authorized implementation then follows the smallest suitable workflow. See the
[project-facing review boundary](assets/specs/README.md#create-only-what-the-work-needs).

### Fact sources

| Document | Owns |
| --- | --- |
| `spec.md` | Observable outcome, scope, constraints, acceptance, feature state |
| `design.md` | Evidence, invariants, hypotheses, contracts, alternatives, design delta |
| `plan.md` | Delivery slices, gates, progress, verification, rollback |
| `explorations/*.md` | Bounded spike process evidence (not living design or delivery state) |

Link between documents; do not copy conclusions. Never add a second task board that duplicates
plan progress.

### Evidence language

| Label | Meaning |
| --- | --- |
| `Observed` | Directly demonstrated fact |
| `Hypothesis` | Falsifiable candidate judgment |
| `Open` | Missing information blocks a safe decision |
| `Decision` | Reviewed conclusion accepted for an explicit scope |

Classify unknowns before exploring: `Requirement decision`, `Contract evidence gap`,
`Technical hypothesis`, or `Implementation concern`. Full vocabulary:
[references/evidence-model.md](references/evidence-model.md).

## Quick start

From this skill directory, initialize a repository:

```bash
# Preview first when the repo is non-empty or conventions are unclear
python3 scripts/init_feature_specs.py --dry-run /path/to/repo

python3 scripts/init_feature_specs.py /path/to/repo
```

The default single-project mode:

- Copies only core assets: `specs/README.md` and `spec` / `design` / `plan` templates
- Refuses to overwrite files that differ from the bundled copies
- Does **not** edit `AGENTS.md`

After initialization:

1. Adapt project-local statuses, validation commands, ADR location, and module vocabulary.
2. Add one routing sentence to the repository `AGENTS.md` only if it does not already point at
   `specs/README.md`.
3. Remove irrelevant placeholders before using a template for a real feature.
4. Localize newly initialized prose to the repository’s documentation language when needed
   (`assets/demo/zh-CN/` is a non-authoritative Simplified Chinese example; `assets/specs/` is
   the semantic source of truth).

## Optional cross-repository mode

Use `$feature-specs` to set up a repository group, or initialize its coordination files directly:

```bash
python3 scripts/init_feature_specs.py /path/to/group-workspace --cross-repo \
  --repo api=../service-api --repo worker=../worker --repo deploy=../deploy --dry-run

python3 scripts/init_feature_specs.py /path/to/group-workspace --cross-repo \
  --repo api=../service-api --repo worker=../worker --repo deploy=../deploy
```

Member paths resolve from the workspace root and may also be absolute. Members must already be
Git checkouts; the new coordination directory may be absent. Preview does not create it.

This mode adds a `repositories.json` member map, root guidance, a feature/evidence index, a
cross-repository workflow supplement, and a standalone Codex launcher alongside the core templates.
The same conflict checks apply to all generated files. It does not modify member files or run Git.

Complete adoption by documenting repository responsibilities, localizing prose, registering
existing feature owners, and connecting member-local navigation. A member can belong to several
groups through one local navigation page. See [the cross-repository guide](references/cross-repo.md).

From the generated workspace, preview or start a session with:

```bash
python3 scripts/start_codex.py --dry-run
python3 scripts/start_codex.py
```

For current Claude Code with native `AGENTS.md` support, run from the same workspace root with
one `--add-dir` per mapped member, for example:

```bash
claude --add-dir '../service-api' --add-dir '../worker' --add-dir '../deploy'
```

Confirm native support is actually available; a new version alone does not establish loading.
Keep these manual arguments aligned with `repositories.json`. Existing `CLAUDE.md` imports or
symlinks to `AGENTS.md` can remain. Check the effective loading policy, loaded context and skill
installation using the [Claude adoption instructions](references/cross-repo.md#initialize-the-coordination-files).
Directory access does not automatically load member/group instructions; follow the applicable
entry and local cross-repository navigation.

Routine work then follows the group's local guidance. The workspace and launcher operate without
access to the skill installation or any particular existing coordination repository.

Member navigation links each feature to this repository's responsibility and authoritative
delivery record, or directly to its slice in the overall plan. An independent local feature may
have local specs; a small contribution need not duplicate the entire spec/design/plan set.

When entering design from a single code repository, default to the current agent continuing
design and implementation locally. Apply the
[collaboration decision](assets/optional/cross-repo/specs/cross-repo.md#decide-whether-collaboration-is-needed)
before opening or dispatching other member agents.

Within a group, each participating project defaults to one managed tab that advances authorized
work from accepted specs, including investigation, implementation, verification and evidence-based
corrections, without per-task dispatch. Clarify unclear project responsibilities before implementing
the affected change. See [project-tab autonomy](assets/optional/cross-repo/specs/cross-repo.md#project-tabs-and-autonomous-progress).

### Optional Herdr member tabs

Add `--herdr` to the cross-repository initialization command to install `HERDR.md`, `herdr.json`
and `scripts/open_repo_tab.py`. From the generated group:

```bash
python3 scripts/open_repo_tab.py --workspace <Herdr-workspace-ID> --repo api --agent codex --dry-run
python3 scripts/open_repo_tab.py --workspace <Herdr-workspace-ID> --repo api --agent codex
python3 scripts/open_repo_tab.py --workspace <Herdr-workspace-ID> --repo api --agent claude --model opus
```

The optional tool opens only the selected member, reuses this group's managed tab/conversation,
and creates one when absent, keeping user-opened sessions separate. It can submit an explicit
`--prompt` to a ready agent. Machine-specific shell preparation belongs in a
host-local profile outside repositories. Success, approval, startup failure and timeout leave the development tab and
agent open for later interaction. See [Herdr adoption](references/herdr.md).

Shared defaults stay in group `herdr.json`. Host settings are loaded afterward from
`$XDG_CONFIG_HOME/feature-specs/herdr.json` (default `~/.config/feature-specs/herdr.json`), independently
for Codex and Claude. Each supplied field replaces the group value; `[]` clears it and omitted
fields inherit. A new machine without this file uses group defaults. Use `--dry-run` to inspect
effective preparation, native arguments and loaded configuration paths.

To choose a model for one launch, ask the agent to open a Claude tab with that model or pass
`--model <model>`. This overrides configured model arguments without changing configuration.
Omitting it adds no model argument; when native arguments also omit a model, Claude uses its
current default.
An explicit model request is rejected if a live agent is already present; its conversation is
retained and no task is submitted. Reopen without `--model` to continue that session.

For Claude only, `--effort <level>` can also be set in conversation or on the command line.
Explicit effort overrides native effort arguments; if neither supplies it, new Claude agents
request `max`. Claude resolves unsupported effort to a supported lower level, including `xhigh`
when available; see [Herdr adoption](references/herdr.md) for scope and precedence. Existing
conversations retain their effort, and explicit launch overrides are rejected on reuse.

With this integration installed, agents automatically select member tabs for tasks requiring
collaboration under those rules when `HERDR_ENV=1` and the CLI/server are usable and compatible,
unless an alternative backend was explicitly chosen or Paseo context requires verification under
the rule below. Verified, usable Paseo context takes precedence over automatic Herdr routing;
unverifiable context falls back to ordinary work.
User opt-out takes precedence; other environments follow the ordinary workflow. Only members needed for the task
are opened. During agent-assisted group setup in Herdr without an explicit alternative backend or
candidate Paseo context, the skill includes `--herdr` by default; direct initializer calls still
use the explicit flag.

### Optional Paseo member agents

Add `--paseo` to cross-repository initialization to install native-agent guidance in `PASEO.md`:

```bash
python3 scripts/init_feature_specs.py /path/to/group-workspace --cross-repo --paseo \
  --repo api=../service-api --repo worker=../worker
```

Use `--herdr --paseo` to make both options available. An explicit task choice overrides an adopted
group default; both take precedence over environment routing. Without an explicit choice, a
present `PASEO_AGENT_ID` triggers read-only verification on the selected local daemon. Once its
full ID, launch cwd, non-archived state and native operations are verified, the agent automatically
selects Paseo for tasks requiring collaboration, before Herdr, without another Paseo request.
Unverifiable context falls back to ordinary work. Environment recognition itself does not
trigger collaboration or override user limits.

During authorized agent-assisted group setup, verified Paseo routing includes `--paseo` by
default. Direct initializer calls still require explicit flags and do not probe the environment.

The guide uses native `paseo run/send/inspect/wait` operations, group/member labels and explicit
member-checkout placement. New members default to the verified coordinator's provider, mode,
model and thinking, with explicit task/group settings taking precedence. The guide passes resolved
settings as CLI flags and checks provider/model compatibility. It reuses managed conversations
with their existing settings and retains agents/workspaces after work or timeout. Paseo owns
provider configuration; Herdr's shell setup and native arguments are not reused. No additional
control helper is installed. See [Paseo adoption](references/paseo.md).
The CLI contract was checked against 0.17.4 on Linux. A live local Claude session verified context
recognition and routing decisions; inherited launch settings, member dispatch, write permissions
and other providers remain outside that live evidence. See the [delivery record](specs/20261130-paseo-selection/plan.md).

## Repository layout

```text
feature-specs/
├── SKILL.md                      # Skill entry: when to invoke, rules, validation
├── agents/openai.yaml            # Agent interface metadata
├── assets/
│   ├── specs/                    # Core templates installed into a project
│   │   ├── README.md
│   │   └── _template/
│   │       ├── spec.md
│   │       ├── design.md
│   │       └── plan.md
│   ├── optional/
│   │   ├── exploration.md       # Optional bounded-spike template
│   │   ├── cross-repo/          # Optional coordination files and standalone launcher
│   │   ├── herdr/               # Optional member-tab guide, configuration and helper
│   │   └── paseo/               # Optional native member-agent guide
│   └── demo/zh-CN/               # Example Chinese initialization (non-authoritative)
├── references/
│   ├── evidence-model.md         # Epistemic labels, unknown classification, evidence class
│   ├── cross-repo.md             # On-demand group setup and repair guidance
│   ├── herdr.md                  # Optional Herdr setup and session-retention rules
│   └── paseo.md                  # Optional Paseo selection and native-agent operations
├── scripts/init_feature_specs.py # Safe project/workspace initializer
└── tests/
    ├── test_initialization.py    # Initializer and generated-launcher behavior
    └── test_herdr_tabs.py        # Optional Herdr lifecycle and preparation behavior
```

## Project workflow (after init)

Feature directories default to `YYYYMMDD-feature-name` unless the project defines another
convention. Create only the documents the work needs:

| Scenario | `spec.md` | `design.md` | `plan.md` |
| --- | --- | --- | --- |
| Clear one-off local change | optional | optional | optional |
| Untracked bounded spike | optional | required | do not create |
| Cross-session tracked feature | required | as uncertainty requires | as delivery complexity requires |
| Multi-slice delivery | required | validated, or explain why unnecessary | required |

If `plan.md` exists, `spec.md` must exist. Slice completion is based on an observable outcome and
a gate—not on creating files or abstractions.

### Design-first

```text
Idea → Spec (when tracked) + Draft Design
    → Optional Spike → Revise / Validate Design
    → Plan → Production Implementation → Verify
```

### Prototype-first

```text
Idea → Bounded Spike → Retrospective Design → Review
    → keep / rework / discard
    → Validate Design → Plan → Production Implementation → Verify
```

A spike or retained prototype is **not** automatically production implementation. `keep` only
means prototype code may remain; before cross-session or multi-slice expansion, make the
corresponding design `Validated` and create a plan (or the project’s equivalent delivery record).

For material design changes, existing final verification includes checking the final implementation,
design, and public descriptions for consistency and unnecessary remnants of intermediate approaches.
See the [completion boundary](assets/specs/README.md#completion-boundary).

## Project authority

1. Read the nearest project guidance and existing documentation workflow first.
2. Follow an existing project convention unless the user asks to replace or repair it.
3. Keep project-specific protocol, module, test, and deployment rules in the repository—not in
   this skill.

## Validation

Run initializer tests (including Paseo installation), generated-launcher and optional Herdr
behavior tests with Python 3.9+:

```bash
python3 -m unittest discover -s tests -v
```

These tests use temporary local checkouts and substitute Codex/Herdr executables. They verify
file behavior, native arguments, preparation order, conversation reuse and retention on failures;
they do not prove agent decisions, effective sandbox permissions or real integration results.
Paseo tests cover optional installation and coexistence rather than native-agent runtime behavior.

## Documentation

| Doc | Language |
| --- | --- |
| [README.md](README.md) | English (this file) |
| [README.zh.md](README.zh.md) | 简体中文 |
| [SKILL.md](SKILL.md) | Skill rules for agents |
| [assets/specs/README.md](assets/specs/README.md) | Project-facing specs workflow |
| [references/evidence-model.md](references/evidence-model.md) | Evidence and decision model |
| [references/cross-repo.md](references/cross-repo.md) | Optional repository-group adoption |
| [references/herdr.md](references/herdr.md) | Optional Herdr member tabs |
| [references/paseo.md](references/paseo.md) | Optional Paseo native member agents |

## License

Unless otherwise stated by the repository owner, use and adapt under the same terms as the
containing project or skill pack that ships this skill.
