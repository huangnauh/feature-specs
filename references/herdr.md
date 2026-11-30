# Optional Herdr adoption

Read this for Herdr member-tab adoption or environment-based routing in a repository group.
For existing groups, prefer their local HERDR.md and member navigation. This mode supplements the
[cross-repository workflow](cross-repo.md); it does not replace feature ownership with terminal state.

## Install and configure

Add `--herdr` to `scripts/init_feature_specs.py <workspace> --cross-repo --repo NAME=PATH ...`.
It installs `HERDR.md`, `herdr.json` and `scripts/open_repo_tab.py`; ordinary modes are unchanged.
For an adapted existing group, review and copy only missing optional files rather than overwrite
its core guidance with the initializer. Localize the installed guide to its established language.

Keep portable group defaults in `herdr.json`. Machine-specific shell preparation and native CLI
workarounds belong outside repositories, in `$XDG_CONFIG_HOME/feature-specs/herdr.json` (default
`~/.config/feature-specs/herdr.json`). Both use `agents.<kind>.before_start` and `agents.<kind>.args`.
Host fields override group fields independently; arrays replace, `[]` clears and omission inherits.
See the installed [HERDR.md asset](../assets/optional/herdr/HERDR.md) for discovery and launch semantics.

When migrating an existing group, preserve its effective host settings in the local profile before
removing them from group config and shared instructions. Do not distribute that profile through
the initializer or assume either agent's preparation is fixed across machines. The
[bootstrap exploration](../explorations/20261116-herdr-agent-proxy-bootstrap.md) remains historical
evidence about one host, not a portable configuration recipe.

## Operate the requested group

First apply the group's [collaboration decision](../assets/optional/cross-repo/specs/cross-repo.md#decide-whether-collaboration-is-needed);
entry from a single code repository defaults to local progress by the current agent. For tasks
that qualify and have neither an explicit alternative choice nor candidate Paseo context, use
the installed group's HERDR.md to select Herdr automatically when running inside usable Herdr,
unless the user opts out or
forbids delegation/new tabs. Adoption of that rule authorizes task-scoped member tabs without
another Herdr request; it does not authorize unrelated tasks or native subagents. Outside Herdr or when its runtime is
unavailable/incompatible, continue the ordinary cross-repository workflow and report the fallback.

With no explicit backend choice, a present `PASEO_AGENT_ID` first follows
[Paseo context verification](paseo.md#install-and-select). Verified, usable Paseo context selects
Paseo before Herdr; unverifiable context requires the ordinary-workflow fallback. An explicit
Herdr task choice or adopted group default still takes precedence over environment routing.

Read the release-matched `herdr --skill` if not already loaded. Verify `HERDR_ENV=1`, runtime
compatibility and installed syntax. The detailed selection and workspace rules live in the
installed [HERDR.md asset](../assets/optional/herdr/HERDR.md). Missing optional files are installed
during authorized setup/repair, not by reinitializing an established group on each routine task.
Environment selection happens in the agent workflow; the helper still requires explicit IDs.

From the group, run `python3 scripts/open_repo_tab.py --workspace <ID> --repo <NAME> --agent codex`.
Use `--agent claude` for Claude, `--dry-run` for a no-API preview, and optional `--prompt` for a
ready agent. When a user requests a model in conversation, pass `--model <model>` for the new
launch rather than editing configuration. It overrides configured model arguments for this
invocation only. A matching live agent causes an explicit model request to fail with retained
identities before any task is submitted; the helper does not switch or restart live sessions.
Claude also accepts a per-launch `--effort low|medium|high|xhigh|max`. Explicit effort overrides
native effort arguments, otherwise they apply; without either the helper requests `max`.
Claude resolves unsupported levels to the highest supported level at or below the request,
including `xhigh` where available. See the installed guide for capability and environment
precedence limits. Codex's effort behavior is unchanged, and an explicit effort on a live
Claude agent is rejected before prompting.
Default to one managed tab per project within this group; inspect and reuse this
group's managed member tab and agent kind, or create one when absent. Keep user-opened sessions
and other groups' agents separate even when the checkout matches. Orient the managed agent to
member navigation, the feature and authorized scope so it can advance that scope from the current
delivery record without per-task dispatch. The installed
[project-tab autonomy rules](../assets/optional/cross-repo/specs/cross-repo.md#project-tabs-and-autonomous-progress)
own responsibility clarification and writeback. Actual returned pane/agent IDs remain the
control targets.

The helper opens only the selected member. It reuses the matching managed tab and live agent,
preserving the conversation. A changed/ambiguous layout, mismatched cwd or agent kind, busy shell,
or working/blocked agent needs inspection; a user's separate session is not a fallback target.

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

For Claude, validate the effective member instruction entry and navigation using the
[group adoption rules](cross-repo.md#initialize-the-coordination-files). Native discovery,
existing imports and existing symlinks are separate entry paths. Adding the coordination root
with `--add-dir` does not automatically load its `AGENTS.md`; the member must follow its local
navigation to group rules. Preserve existing symlinks and edit their targets when adapting guidance.

## Validate adoption

Verify local progress links, dry-run output, preparation order, selected cwd and retained IDs.
Use the subprocess behavior tests for failures, reuse and both agent kinds, then a bounded live
task appropriate to the user's authorization. Keep its tab/session open. Scope actual claims to
the versions, agent kinds and runtime paths observed; configuring Claude does not prove its
model/session path has been exercised.
