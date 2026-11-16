# Optional Herdr member tabs

Use this only when the user requests Herdr organization or delegation. It requires a compatible
running Herdr session; behavior is tested against Herdr 0.9.5 on Linux. Read `herdr --skill`
before controlling the session, and check the installed CLI rather than assuming newer syntax.

## Open a member

Choose the intended Herdr workspace explicitly. If creating one is requested, use
`herdr workspace create --cwd <coordination-root> --label <group-name> --no-focus` and take the
workspace ID from its JSON response. Then, from this coordination repository:

```bash
python3 scripts/open_repo_tab.py --workspace <workspace-id> --repo <member-name> --agent codex --dry-run
python3 scripts/open_repo_tab.py --workspace <workspace-id> --repo <member-name> --agent codex
python3 scripts/open_repo_tab.py --workspace <workspace-id> --repo <member-name> --agent claude
```

Only the selected repository is opened. The helper identifies its own tab by repository and agent
label, reuses a matching live conversation, and does not send shell preparation into a running
agent. Ambiguous layouts or occupied shells remain available for manual inspection.

An optional `--prompt` submits a task to a ready agent and waits for a settled state, bounded by
`--timeout-ms` (default 60000). Include the member navigation/overall feature, assigned slice,
write scope, verification gate and evidence owner in that task. A returned idle/done state is not
proof of feature acceptance; inspect the result and actual verification evidence.

## Agent-specific preparation

`herdr.json` owns native agent arguments and `before_start` shell commands. Its generic defaults
are empty. Configure these from the user's group/host instructions; no model is selected by the
helper. Preparation executes in the target interactive shell and must complete successfully
before agent startup. Codex and Claude have separate settings.

For a host that explicitly requires proxy preparation only for Codex, configure Codex
`before_start` as `["proxy"]` and leave Claude's list empty. This is not a universal requirement.
On a host where a shared Codex daemon carries stale pane context, `--no-daemon` can be configured
in Codex's `args` after validating that launch path. Do not silently change a running daemon.

## Preserve continuation

The helper leaves development tabs and agent conversations open after success, startup failure,
approval prompts or timeout. It never automatically sends /quit, interrupts an agent, or closes
panes/tabs/workspaces. The returned live IDs support inspection and later interaction.

Do not submit the same task again merely because a wait timed out: inspect the retained agent and
its output first. Approval dialogs remain for the user. Working or blocked agents do not receive
new prompts from this helper. Reopen without `--prompt` to locate an existing conversation.
