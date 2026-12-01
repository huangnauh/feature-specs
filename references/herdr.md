# Optional Herdr adoption

Read this for Herdr member-tab adoption in a repository group.
For existing groups, prefer their local `HERDR.md` and member navigation. This mode supplements the
[cross-repository workflow](cross-repo.md); it does not replace feature ownership with terminal state.

## Install and configure

Add `--herdr` to `scripts/init_feature_specs.py <workspace> --cross-repo --repo NAME=PATH ...`.
It installs `HERDR.md`, `herdr.json` and `scripts/open_repo_tab.py`; ordinary modes are unchanged.
For an adapted existing group, review and copy only missing optional files rather than overwrite
its core guidance with the initializer. Follow the [existing-group adoption rules](cross-repo.md#initialize-the-coordination-files)
to merge required shared policy sections before updating the guide. Localize it to the group's language.

Keep portable group defaults in `herdr.json` and machine-specific settings in the host profile
defined by [agent-specific preparation](../assets/optional/herdr/HERDR.md#agent-specific-preparation).
That guide owns the schema, profile location, configuration precedence, and launch semantics.

When migrating an existing group, preserve its effective host settings in the local profile before
removing them from group config and shared instructions. Do not distribute that profile through
the initializer or assume either agent's preparation is fixed across machines. The
[bootstrap exploration](../explorations/20261116-herdr-agent-proxy-bootstrap.md) remains historical
evidence about one host, not a portable configuration recipe.

## Operate the requested group

Apply the shared [backend-selection policy](../assets/optional/cross-repo/specs/cross-repo.md#select-a-collaboration-backend).
For Herdr, follow the group's installed `HERDR.md`; the bundled
[guide](../assets/optional/herdr/HERDR.md) supplies the setup template. It owns runtime readiness,
workspace/pane identity, member discovery, launch settings, and continuation.

From the group, run `python3 scripts/open_repo_tab.py --workspace <ID> --repo <NAME> --agent codex`.
Use `--dry-run` for a no-API preview. Follow [Open a member](../assets/optional/herdr/HERDR.md#open-a-member)
for agent kind, per-launch model/effort choices, session reuse, and task submission. The helper
requires explicit workspace/member IDs; it does not choose the collaboration backend.

## Validate adoption

Verify local progress links, dry-run output, preparation order, selected cwd and retained IDs.
Use the subprocess behavior tests for failures, reuse and both agent kinds, then a bounded live
task appropriate to the user's authorization. Keep its tab/session open. Scope actual claims to
the versions, agent kinds and runtime paths observed; configuring Claude does not prove its
model/session path has been exercised.
