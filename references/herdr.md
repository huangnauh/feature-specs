# Optional Herdr adoption

Read this only for user-requested Herdr member tabs or their integration into a repository group.
For existing groups, prefer their local HERDR.md and member navigation. This mode supplements the
[cross-repository workflow](cross-repo.md); it does not replace feature ownership with terminal state.

## Install and configure

Add `--herdr` to `scripts/init_feature_specs.py <workspace> --cross-repo --repo NAME=PATH ...`.
It installs `HERDR.md`, `herdr.json` and `scripts/open_repo_tab.py`; ordinary modes are unchanged.
For an adapted existing group, review and copy only missing optional files rather than overwrite
its core guidance with the initializer. Localize the installed guide to its established language.

The group owns `herdr.json`:

- `agents.codex.before_start` and `agents.claude.before_start`: shell command arrays for the
  requested agent, empty in generic assets;
- each agent's `args`: native CLI arguments, also empty by default.

Apply user-authorized host preparation here. A host that requires proxy preparation only for
Codex can use `before_start: ["proxy"]` for Codex and leave Claude's list empty. If a shared
Codex daemon carries stale pane context, configure native `--no-daemon` after validating that
launch path locally. Keep these choices in the group configuration, outside universal defaults.
The [bootstrap exploration](../explorations/20261116-herdr-agent-proxy-bootstrap.md) is a concrete
host-specific example, not a requirement for other groups.

## Operate the requested group

Read the release-matched `herdr --skill` if not already loaded. Verify `HERDR_ENV=1`, runtime
compatibility and installed syntax. Do not create layout unless the user requested it. Choose
the intended server and workspace explicitly; do not infer ownership from a stale inherited pane
ID or another client's focused tab. A new workspace, when requested, uses the coordination cwd.

From the group, run `python3 scripts/open_repo_tab.py --workspace <ID> --repo <NAME> --agent codex`.
Use `--agent claude` for Claude, `--dry-run` for a no-API preview, and optional `--prompt` for a
specific ready-agent task. Include the local progress route, owning contract, slice, write scope,
verification gate and evidence owner. Actual returned pane/agent IDs remain the control targets.

The helper opens only the selected member. It reuses the matching managed tab and live agent,
preserving the conversation. A changed/ambiguous layout, mismatched cwd or agent kind, busy shell,
or working/blocked agent needs inspection rather than taking over unrelated work.

Preparation is executed in the target shell and its completion gates startup. A subprocess in
another terminal cannot change that shell's environment. Never send proxy commands into an
already-running agent, and do not apply Codex preparation to Claude.

## Retain the user's development context

Keep development tabs and their agent conversations open after tasks settle, including success,
startup failure, approval or timeout. Do not automatically send /quit, interrupt, close layout or
stop a server. The user may continue directly in the same tab or reopen it through the helper.
If an explicitly disposable test requires cleanup, obtain that scope separately; member
development tabs are retained by default.

Handle approval UIs through the user. After timeout, inspect live state/output and artifacts
before resubmitting; a task may already have executed. Idle/done is an interaction state, not an
acceptance result. Write real progress to the member delivery owner and combined results to the
overall plan, with navigation links and without an extra runtime status file.

## Validate adoption

Verify local progress links, dry-run output, preparation order, selected cwd and retained IDs.
Use the subprocess behavior tests for failures, reuse and both agent kinds, then a bounded live
task appropriate to the user's authorization. Keep its tab/session open. Scope actual claims to
the versions, agent kinds and runtime paths observed; configuring Claude does not prove its
model/session path has been exercised.
