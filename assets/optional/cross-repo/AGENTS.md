# Cross-repository coordination

- Use [repositories.json](repositories.json) for member names and checkout paths. Find the
  relevant feature and its authoritative owner through [specs/index.md](specs/index.md).
- Follow [specs/README.md](specs/README.md) and the [cross-repository supplement](specs/cross-repo.md).
  For routine work, read the relevant acceptance/contract and current delivery slice; load old
  experiments, raw logs, and unrelated ADRs only when a specific evidence gap requires them.
- Each member's navigation must route the feature to its own responsibility and authoritative
  delivery record or overall-plan slice. Recover current work, blockers and verification there;
  local completion and whole-feature acceptance remain separate claims.
- Before working in a member checkout, read its root and target-path `AGENTS.md` /
  `AGENTS.override.md` guidance. Added write roots do not replace instruction discovery, and this
  workspace's coordination rules do not replace member engineering rules.
- Preserve existing feature ownership and document roles. New cross-repository features keep
  their overall requirements, shared contracts, and combined delivery in this workspace;
  member-internal design, experiments, and local verification stay in their owning repositories.
- Keep indexes as ownership and link routing only. Write authoritative conclusions to their
  design/contract owner and delivery results to their existing plan or equivalent record.
  A combined result is recorded once and referenced by other documents.
- Record actual participating revisions, dirty change scope, configuration, and test inputs for
  combined evidence. Local completion, integration verification, and deployment acceptance are
  separate claims. A later commit is a retained outcome, not a historical execution snapshot.
- If optional Herdr tooling is installed and requested, follow the local `HERDR.md`. Leave member
  development tabs and agent conversations open after work or waits settle; closing them requires
  an explicit user request.
