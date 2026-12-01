# Feature Specs

Use `specs/` as the entry point for tracked feature requirements, living design, delivery progress,
and verification. Name feature directories `YYYYMMDD-feature-name` unless the project defines
another stable convention.

## Create only what the work needs

| Scenario | `spec.md` | `design.md` | `plan.md` |
| --- | --- | --- | --- |
| Clear one-off local change | optional | optional | optional |
| Untracked bounded spike | optional | required | do not create |
| Cross-session tracked feature | required | as uncertainty requires | as delivery complexity requires |
| Multi-slice delivery | required | validated, or explain why unnecessary | required |

If `plan.md` exists, `spec.md` must exist. Do not create empty review, exploration, or artifact
directories.

Read-only reviews, including simplification surveys, end with findings in the conversation by
default; do not create a feature, exploration, or report file unless requested. State the inspected
scope and source identity when material. For each worthwhile finding, identify the code and real
callers, concrete maintenance cost, proposed change, behavior impact, and distinguishing verification.
A short or empty list is valid. Stop after reporting when the request is review-only. When
implementation is authorized, choose an existing workflow for that scope and risk; do not ask
again for authorization already given. A review alone is not a reason to run a spike.

## Fact-source roles

- `spec.md`: observable outcome, goals, constraints, non-goals, acceptance, feature state,
  priority, ownership, dependencies, and blockers.
- `design.md`: evidence, invariants, hypotheses, open questions, candidate contracts, solution,
  alternatives, failure semantics, compatibility, and design delta.
- `plan.md`: delivery slices, dependency order, current progress, executed verification, rollback,
  and residual delivery risk.
- `explorations/*.md`: traceable process evidence for one bounded spike; not current design or
  delivery state.

Keep requirement changes in spec, technical changes in design, and implementation progress in
plan. Link between documents rather than copying conclusions.

For applicable failure paths, spec owns caller-visible promises and acceptance, design explains
effect timing, resource ownership and retry semantics, and plan owns verification of those promises.
Use only the failure scenarios relevant to the feature.

Use completion evidence in a spec without a plan only for a local, single-slice tracked change that
does not need cross-session delivery. Multi-slice, cross-session, or retained-spike delivery uses
a plan by default. An established project may instead use its documented equivalent authoritative
delivery record.

Do not add another task board that repeats active plan state.

## Evidence language

Use these labels when the distinction changes technical judgment:

- `Observed`: directly demonstrated fact.
- `Hypothesis`: falsifiable candidate judgment.
- `Open`: missing information prevents a safe decision.
- `Decision`: reviewed conclusion accepted for an explicit scope.

Design validation and ADR acceptance promote only the explicitly covered scope. Record validation
as `Executed`, `Static evidence`, `Not executed`, and `Residual risk`. Never report suggested
commands as executed.

Before exploring, classify the unknown:

- `Requirement decision`: an unresolved user or product choice materially changes outcome, scope,
  or acceptance; ask only when the user, accepted requirements, or an ADR has not already
  delegated or resolved it. Do not choose it through implementation.
- `Contract evidence gap`: audit the authoritative source contract, direct call chain, test,
  schema, or runtime fact, or run a minimal bounded probe before dependent production logic.
- `Technical hypothesis`: run a falsifiable bounded experiment.
- `Implementation concern`: handle it in the plan with `Code -> Verify`.

## Evidence-driven technical corrections

The executing project owns ongoing technical validation of the specs within its responsibility:

1. Preserve confirmed requirements, constraints, acceptance, and authorization boundaries. Check
   factual statements, technical hypotheses, and implementation choices against evidence; their
   filename or a `Validated` status does not make them immutable requirements.
2. When exploration, implementation, or testing exposes an omission, contradiction, or failure,
   inspect relevant existing implementations, direct call chains, tests, and target contracts;
   run a minimal probe when needed. Similar code is a lead whose conditions and applicability
   must be checked before reuse.
3. Within authorized scope, correct evidence-backed technical errors without waiting for another
   task dispatch or coordinator approval when confirmed requirements, acceptance, and public
   contracts remain unchanged. Update the authoritative design, affected technical statements,
   delivery plan, implementation, and tests as needed. Correcting a false description of an
   existing contract does not change that contract. Preserve applicable project review and ADR
   gates, and record the prior assumption, counterevidence, revised conclusion, and its scope
   without rewriting historical verification.
4. Escalate unresolved material choices that change requirements, scope, acceptance, public
   behavior, authentication boundaries, repository responsibilities, or authorized operations.
   Ask only for the decision or authorization not already delegated or resolved; pause affected
   work while clearly owned, independent work can continue.

## Workflow

### Design-first

```text
Idea -> Spec when tracked + Draft Design
     -> Optional Spike -> Revise / Validate Design
     -> Plan -> Production Implementation -> Verify
```

### Prototype-first

```text
Idea -> Bounded Spike -> Retrospective Design -> Review
     -> keep / rework / discard
     -> Validate Design -> Plan -> Production Implementation -> Verify
```

A spike or retained prototype is not automatically production implementation.

## Statuses

Feature:

- `Exploring`: material unknowns remain.
- `Shaping`: outcome, scope, or acceptance is still converging.
- `Ready`: requirements are stable and implementation prerequisites are satisfied.
- `Implementing`: at least one delivery slice is active.
- `Verifying`: implementation exists but required verification remains.
- `Blocked`: a named external fact, dependency, environment, or authorization prevents progress.
- `Completed`: acceptance, verification, documentation, and state writeback are complete.
- `Superseded`: a named successor replaces the feature.

Design:

- `Exploring | Proposed | Validated | Superseded`

Plan:

- `Draft | Ready | In Progress | Verifying | Blocked | Replan Required | Completed`

Set `Replan Required` when evidence invalidates a key assumption or implementation would change an
accepted contract. Update design and plan before continuing affected implementation. Apply the
[technical-correction rules](#evidence-driven-technical-corrections) to determine whether a decision
or approval is missing; the status itself does not require user or coordinator approval.

## Bounded explorations

Create an exploration only when the spike is risky, cross-cutting, disposable, compares competing
approaches, or would otherwise bury the living design in process detail.

Record:

1. question, hypothesis, and falsification condition;
2. invariants, scope, and stop conditions;
3. environment, actual source/worktree state, relevant change scope, and reproducible actions;
4. meaningful attempts, failures, and forced adjustments;
5. executed, static, and unexecuted evidence plus residual risk;
6. hypothesis result and implementation disposition;
7. design impact and an explicit exit decision.

Use `Supported | Revised | Rejected | Inconclusive` for the hypothesis result. Use
`keep | rework | discard` separately for prototype disposition.

### Exploration exit and delivery promotion

- End an exploration as soon as the question or falsification condition is answered. Record the
  result, disposition, design impact, and an explicit exit—for example, stop, promote retained
  work into design and delivery, or run one distinct next experiment. No fixed literal is required
  unless project tooling defines one.
- `keep` does not make a prototype production implementation. Before cross-session or multi-slice
  expansion, make the corresponding delivery design `Validated` and create a plan or use an
  established project-defined equivalent authoritative delivery record. In this bundled specs
  workflow, use a plan; otherwise split, rework, or stop.
- Do not chain equivalent operations, pages, or adapters as repeated spikes once a representative
  contract pattern is established. Continue them under the plan unless a new fact source, trust
  boundary, protocol shape, or failure model appears.
- Do not append routine delivery progress to a concluded exploration or design delta.
- A dirty worktree is a normal code-bearing exploration state. Record the base ref when available,
  `clean | dirty`, and relevant change scope. Preserve a diff/artifact identity only when exact
  reproduction materially affects the decision or support claim. Label a later commit only as the
  retained outcome, not as the historical execution snapshot.

## Project-defined auxiliary documents

A project or feature may add an auxiliary document when its concrete problem requires one. Define
the document's role and authoritative fact source locally. Do not treat one-off artifacts as
cross-project conventions, add them to the core template set, or let them duplicate feature state.

An auxiliary capability matrix may be the sole per-item mapping and delivery ledger when its role
is explicit. In that case, plan owns batches/stages/gates, spec does not copy item counts, design
records only new or invalidated contract patterns, and explorations do not accumulate delivery
progress.

## Completion boundary

Complete a slice by its observable outcome and evidence gate, not by creating files, types,
interfaces, or abstractions. Completion, compatibility, and support claims must not exceed actual
evidence coverage.

For a delivery with material design changes, check the final implementation, design, and public
descriptions for consistency before acceptance. Check whether state, adapters, or constraints left
by intermediate approaches still serve real callers or invariants. Apply the
[technical-correction rules](#evidence-driven-technical-corrections) to any findings; record only
changes to authoritative facts. Include this review in existing final verification rather than
adding a cleanup stage or automatically repeating tests.
