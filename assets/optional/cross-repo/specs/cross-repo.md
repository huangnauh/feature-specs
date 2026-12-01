# Cross-repository workflow supplement

The [core workflow](README.md) owns the shared requirement, design, exploration, status, and
delivery rules. This supplement defines how this group distributes those responsibilities.

## Ownership

Choose feature ownership by requirements and delivery responsibilities. A feature led by one
repository can keep its primary specs there when other repositories only provide read-only
references or small supporting changes, such as documentation or SQL. Link those materials from
the owning specs; their presence does not automatically require a workspace feature. Assess the
need for workspace ownership from shared requirements, contracts, and coordinated delivery,
rather than the number of repositories read or touched.

For workspace-owned features, distribute the authoritative records as follows:

| Material | Authoritative location |
| --- | --- |
| New cross-repository outcome, scope, acceptance, and feature state | Workspace feature `spec.md` |
| Shared contract, provider/caller responsibilities, compatibility, and cross-repository reasoning | Workspace feature `design.md` |
| Combined slices, dependencies, release order, integration gates, and overall delivery | Workspace feature `plan.md` |
| Member-internal design, local delivery, and local verification | Member's established records |
| Member-specific experiment, benchmark scripts, and raw outputs | Member repository, linked from its current design or plan |
| A combined experiment and its process evidence | Owning workspace feature, when actually needed |
| Feature discovery | This workspace's index and member navigation; links rather than duplicate state |

Existing features retain their documented owners and filenames, including repositories where
`plan.md` means design and another document owns delivery. A workspace plan references member
subplans instead of maintaining the same tasks twice. Each execution result has one owning record.

A small member contribution can remain a slice in the overall plan without another full set of
local specs. A separately designed and delivered member feature can have its own local specs.
In both cases, the member's local navigation links feature -> responsibility -> local delivery
record or overall slice -> overall feature. Read that record's current work, blockers and valid
verification when entering from the member. Do not copy status into navigation or equate member
completion with overall acceptance.

Use the core feature templates. In cross-repository features, additionally identify:

- spec: participating repositories, their responsibilities, and relationships to existing features;
- design: contract provider/caller, field and identity ownership, failures/retries, compatible
  version combinations, and conclusions derived from member evidence;
- plan: member changes/PRs, dependency and release order, rollback boundaries, combined gates,
  and links to local delivery records.

## Decide whether collaboration is needed

When entering design from a single code repository, default to the current agent completing
design and subsequent implementation there. Use the current requirements, directly relevant call
chains and contracts to assess whether another repository must implement a core part of the
accepted outcome. Without such evidence,
continue locally without opening or dispatching other member agents. Do not inspect every group
member merely to prove that the work can stay local.

Reading another repository, using its existing capabilities, linking cross-repository documents
or making small supporting edits does not automatically require collaboration. Judge a change by
its necessity for the target behavior and acceptance, not its size or file type: SQL or
configuration can carry a required functional or delivery change.

Organize member-agent collaboration only when evidence establishes that acceptance requires
functional implementation, contract changes or indispensable delivery changes in another
repository, or the user explicitly requests collaboration. Record participating repositories,
responsibilities, dependencies and combined gates in the existing authoritative design or plan,
and follow the applicable authorization and responsibility-clarification rules. Already accepted
cross-repository responsibilities remain evidence; entering from one repository does not cancel
them or relocate the authoritative specs.

Apply this decision before [backend selection](#select-a-collaboration-backend) or other agent
orchestration. Environment recognition itself does not authorize dispatch.

## Select a collaboration backend

This section owns backend selection and failure handling. Herdr and Paseo are peer alternatives.
Their optional local guides, `HERDR.md` and `PASEO.md`, each own the backend's runtime-readiness,
context/identity, member-discovery, and launch checks. Use the bundled guide during setup and the
project-local guide for an adopted group.

After the collaboration decision, honor user limits such as no delegation or no new tabs, then
choose the applicable case:

| Condition | Selection |
| --- | --- |
| The current task explicitly chooses a backend | Use that backend, overriding the group default. |
| No task choice, but the group has an adopted backend default | Use the group default. |
| No task/group choice, and `PASEO_AGENT_ID` is present | Use Paseo only after its guide's context and runtime checks succeed. |
| No task/group choice, no candidate Paseo context, and `HERDR_ENV=1` | Use Herdr only after its guide's context and runtime checks succeed. |
| No backend is selected | Continue the ordinary workflow within existing authorization. |

These are selection cases, not a retry order. Context precedence only resolves automatic selection;
it does not make either backend a standby. Once a backend is chosen or its candidate context is
being checked, a failed context check, unavailable/incompatible runtime, or missing prerequisite
ends that backend path. Report the limitation and continue the ordinary workflow where possible;
record a blocker for work that still requires the selected backend. Do not probe or dispatch
through the other backend after failure. A later explicit user choice can select another backend.
Resolve conflicting explicit choices before dispatch rather than running both for the same task.

Automatic selection under these adopted rules needs no additional backend-specific request. It
authorizes task-scoped member agents, not unrelated work or native subagents. During authorized
group setup, include the selected option, `--herdr` or `--paseo`. Both options may be installed
when requested; installation alone does not start collaboration. The initializer always takes
explicit flags and never probes or operates a runtime. Missing optional guidance belongs to
authorized setup/repair, not routine reinitialization.

## Project tabs and autonomous progress

Use the selected backend's group-managed sessions for project development. Reuse the group's
existing member agent across tasks and features; when none exists, create one through that backend.
Keep sessions opened independently by the user or another group separate, even if their checkout
and agent kind match. Do not adopt those sessions or dispatch group tasks to them. An occupied or
blocked group agent requires inspection rather than falling back to a user's separate session.

By default, one group-managed member agent advances each participating project within this group;
the user's separate sessions do not count toward that default. Within the user's authorized scope,
accepted specs establish the project's work without requiring a coordinator to dispatch each task.

When handing off work, provide the intended outcome, relevant specs, authorization boundaries,
and completion gates. The project tab advances successive executable tasks within that scope
until the gates are met or remaining work depends on an unresolved decision, dependency, or
authorization.

On entry or continuation, follow member navigation to the relevant requirements, current contract,
and authoritative delivery record. Select the next task with clear project responsibility and
satisfied prerequisites. Independently investigate technical questions, run bounded experiments
when needed, implement, verify, and write back consequential findings and actual progress.

Project tabs own ongoing technical validation of their relevant specs. Apply the core
[technical-correction rules](README.md#evidence-driven-technical-corrections) to investigate and
correct evidence-backed errors within authorized scope without per-task dispatch or coordinator
approval. Use the existing design/contract owner and delivery record, including this project's
slice in an overall plan; a document's authoritative location does not reserve its editing for
the coordination tab. Preserve the core decision, review/ADR, evidence, and event-based writeback
boundaries.

If specs leave unclear which project should lead a change or how participating projects divide
the work, discuss and clarify those responsibilities before implementing that change. Record the
resolved responsibilities in the existing authoritative documents. Other clearly owned,
independent work can continue.

The coordination tab handles unresolved responsibilities, cross-project dependencies, shared
contract alignment, and combined acceptance. Use follow-up prompts for new or revised requirements
or authorization, cross-project contract or dependency updates, and answers to unresolved
coordination questions. Routine investigation, implementation, testing, and authoritative writeback already
covered by the authorized scope do not need separate prompts or coordinator approval. Project
tabs maintain their own delivery evidence; local completion remains separate from whole-feature
acceptance.

Keep managed development agents, conversations, and backend-owned tabs/workspaces available after
success, failure, permission waits, or timeout. Stopping, restarting, reloading, archiving, detaching,
closing, or removing them requires explicit user instruction; permission prompts remain for the user.
Inspect live state and results before resubmitting work after an uncertain response or timeout.
An idle/done state describes interaction, not acceptance.

## Discover and preserve conclusions

Start from the topic index and current acceptance/contract and delivery slice. Inspect historical
experiments and raw outputs through their specific evidence links when needed.

When an experiment ends, write its consequential conclusion and scope back to the owning current
design or long-lived contract document. Keep the original experiment as historical evidence. When
later evidence invalidates a conclusion, update the current owner and add a supersession link to
the old record. Changing ownership requires updating both old routes and callers' references.

Members may belong to multiple groups. Use one member-local navigation document listing relevant
groups by topic; root guidance points there. Each feature still has one authoritative owner.

## Combined evidence and acceptance

Record the dimensions material to the claim:

- each actual participating repository's base revision, `clean | dirty`, and relevant changes;
  preserve a diff/patch identity when exact reproduction affects the conclusion;
- runtime path, dependency/backend versions, configuration, environment, and test input identity;
- for comparisons, frozen cases/datasets, expectations and scoring rules, actual model/engine,
  parameters, prompt/configuration identity, and variables controlled or changed;
- executed action and result, artifact links, unexecuted checks, and residual risk;
- for deployment acceptance, actual released artifacts and configuration combination.

Use the core evidence classes. A member's unit tests do not prove a combined contract; an older
deployment result does not establish current environment state. A later commit must be labeled as
the retained result rather than substituted for the original execution snapshot.

Only completion of the required combined gates and acceptance justifies overall completion.
Apply the core event-based writeback rules; ordinary retries and command output do not create a
second status board.
