# Cross-repository coordination

- Use [repositories.json](repositories.json) for member names and checkout paths. Find the
  relevant feature and its authoritative owner through [specs/index.md](specs/index.md).
- Follow [specs/README.md](specs/README.md) and the [cross-repository supplement](specs/cross-repo.md).
  For routine work, read the relevant acceptance/contract and current delivery slice; load old
  experiments, raw logs, and unrelated ADRs only when a specific evidence gap requires them.
- Each member's navigation must route the feature to its own responsibility and authoritative
  delivery record or overall-plan slice. Recover current work, blockers and verification there;
  local completion and whole-feature acceptance remain separate claims.
- Before opening or dispatching member agents, follow the
  [collaboration decision](specs/cross-repo.md#decide-whether-collaboration-is-needed).
  Entry from a single code repository defaults to the current agent continuing locally unless
  evidence establishes acceptance-critical changes elsewhere or the user explicitly requests collaboration.
- Default to one group-managed tab per participating project; reuse this group's agents and keep
  user-opened sessions separate even when their checkout matches.
  Follow
  [project-tab autonomy](specs/cross-repo.md#project-tabs-and-autonomous-progress): progress from
  accepted specs within the authorized scope without per-task dispatch, and clarify unclear
  project responsibilities before implementing the affected change.
- Before working in a member checkout, read the instructions applicable to the current agent and
  target path, respecting their scope, overrides and imports. Discover the relevant `AGENTS.md`,
  agent-specific override files, and Claude instructions/rules when applicable; do not concatenate
  every existing instruction file. Member sessions must follow local cross-repository navigation
  to the relevant group rules and authoritative delivery record. Added write roots do not replace
  instruction discovery, and this workspace's rules do not replace member engineering rules.
- Preserve existing feature ownership and document roles. Choose new feature ownership by
  [requirements and delivery responsibilities](specs/cross-repo.md#ownership). Workspace-owned features keep
  their overall requirements, shared contracts, and combined delivery in this workspace;
  member-internal design, experiments, and local verification stay in their owning repositories.
- Keep indexes as ownership and link routing only. Write authoritative conclusions to their
  design/contract owner and delivery results to their existing plan or equivalent record.
  A combined result is recorded once and referenced by other documents.
- Record actual participating revisions, dirty change scope, configuration, and test inputs for
  combined evidence. Local completion, integration verification, and deployment acceptance are
  separate claims. A later commit is a retained outcome, not a historical execution snapshot.
- After the collaboration decision, honor an explicit task-level or adopted group backend choice.
  With no explicit choice, a present `PASEO_AGENT_ID` calls for read-only context verification
  under optional `PASEO.md`; verified, usable Paseo context selects it automatically before Herdr,
  without another request. Follow that guide for native member-agent discovery, placement and
  reuse. With no candidate Paseo context or explicit alternative choice, optional `HERDR.md`
  selects member tabs automatically inside usable Herdr. Honor user opt-out. Unverifiable Paseo
  context or an unavailable selected runtime requires reporting the ordinary-workflow fallback.
  Missing optional guidance belongs to authorized setup/repair. Leave development tabs, agents
  and their workspaces available after work or waits settle; closing them requires an explicit
  user request.
