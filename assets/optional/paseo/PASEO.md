# Optional Paseo member agents

Use Paseo's native agents for group member work when explicitly selected or automatically
selected from verified Paseo session context. The command contract below was checked against
CLI 0.17.4. Live evidence is limited to read-only context verification and routing decisions in
a local Claude session; member dispatch and write permissions remain unchecked. Check the
installed CLI's help before use.

## Select Paseo

First apply the [collaboration decision](specs/cross-repo.md#decide-whether-collaboration-is-needed).
Honor no-delegation and other user limits. An explicit task backend choice overrides an adopted
group default, and both take precedence over environment routing. If both backends are explicitly
selected without a clear scope, resolve the choice before dispatching member agents.

With no explicit choice, a present `PASEO_AGENT_ID` is a candidate signal that this interaction
is inside Paseo. Verify it read-only on the selected local daemon:

```bash
paseo inspect "$PASEO_AGENT_ID" --json
```

Require a successful lookup, the exact full `Id`, `Archived: false` and a `Cwd` consistent with
this session's launch context. Compare with `PASEO_AGENT_CWD` when available; a shell's cwd may
have changed since launch. After the runtime checks below succeed, select Paseo automatically
for qualifying collaboration without another Paseo request, before automatic Herdr selection.
The caller can be running; it need not be idle. Detecting Paseo does not itself trigger delegation.

These variables can reach descendant processes, so a verified ID may describe an enclosing
Paseo agent rather than uniquely identify the current process. That is useful routing context;
it does not select a member target or authorize taking over the caller. `PASEO_TERMINAL_ID` and
`PASEO_WORKSPACE_ID` alone do not verify a native-agent caller. Use group/member discovery below
to identify recipients.

If the candidate ID cannot be verified or its context conflicts, report the limitation and
continue the ordinary workflow; do not silently route through Herdr. With no candidate ID and
no explicit choice, Herdr's environment rule remains available. Installing this file makes
automatic selection available; it does not itself start collaboration.

Check `paseo --version`, `paseo --json status` and the installed help for `run`, `ls`, `inspect`,
`send`, `wait` and workspace operations. Use `paseo provider ls --json` to inspect provider
availability. These examples target a local daemon whose checkout paths match `repositories.json`.
If selecting another local daemon with `--home`, use that same selector on every command.
Keep the same daemon target for context verification and all subsequent operations; an ID
inherited from a different daemon does not establish context on the selected one.
Remote daemon checkout mapping is outside this guide.

If the CLI/daemon or required native operations are unavailable, report the limitation and use
the ordinary workflow within its existing authorization. Do not automatically start, restart or
upgrade a daemon, switch backends, or fall back to terminal keystroke injection.
Sandbox process visibility can make local status report a running host daemon as stopped;
verify on the host through the platform's permission flow before concluding it is unavailable.

## Discover and reuse a member agent

Resolve the member's checkout from `repositories.json`, relative to the coordination root, and
verify its directory and Git entry. Use the canonical absolute coordination-root path as the
group label, and the map's member key as the repository label. Keep the same labels across tasks
and features. From the coordination repository:

```bash
paseo ls -g --background --label 'feature-specs.group=<absolute-coordination-root>' \
  --label 'feature-specs.repo=api' --json
paseo inspect <full-agent-id> --json
```

Replace all angle-bracket placeholders and the example `api` key before running commands.
Only a successful inventory read establishes presence or absence. Verify the
returned agent's full ID, member cwd, provider, state and pending permissions. The title is for
display, not identity. Keep personal sessions and other groups separate even when cwd/provider
match. Do not import, relabel or send group tasks to those sessions.

Reuse this group's existing member agent and conversation across features. Multiple matches,
a mismatched cwd/provider, running work, errors or pending permissions need inspection before
dispatch. Do not automatically create another agent to bypass them. Launch defaults, including
inherited mode, model and thinking, apply only to a new agent. Keep an existing conversation's
settings; clarify an explicit conflicting request instead of changing, restarting or duplicating
it automatically. Later coordinator-setting changes do not propagate to retained members.

## Create an absent member agent

Only after successful discovery establishes absence, resolve the new agent's launch settings.
Explicit task settings take precedence over adopted group settings. For each setting without
an explicit choice, inherit from the verified coordinating Paseo agent on the selected daemon.
Re-inspect that agent just before creation; do not copy values from another session or stale
launch instructions. Use its `Provider` unless the task/group explicitly selects another one.

```bash
paseo inspect "$PASEO_AGENT_ID" --json
paseo provider models <selected-provider> --thinking --json
```

- Mode: use the coordinator's current `Mode` as `--mode <mode-id>`. Check its exact ID against
  `AvailableModes` or `paseo agent mode <coordinator-id> --list --json` for the same provider.
- Model: use its effective `Model` as `--model <model-id>` and validate the ID in the selected
  provider's model catalog. An explicit model choice overrides only this inherited setting.
- Thinking: use its effective `Thinking` as `--thinking <id>` only when that ID is supported by
  the resolved member model. Recheck compatibility after an explicit model override.

Inspect output can contain display fallbacks: `Model: "-"` is not a model ID; `Mode: "default"`
and `Thinking: "auto"` are not necessarily selectable IDs. Pass `default` or `auto` only when
the corresponding catalog advertises that ID. For a confirmed automatic/unset thinking setting,
omit `--thinking` to retain automatic selection; for a provider with no modes, omit `--mode`.
If a required inherited value is unknown or unsupported, report it and resolve that setting
before creation rather than silently substituting provider defaults or lowering thinking.
Do not translate mode/model/thinking IDs across providers. An explicit different provider needs
its own compatible settings or an explicit choice to use its defaults. When Paseo is explicitly
selected without a candidate `PASEO_AGENT_ID`, there is no coordinator to inherit from; use explicit
task/group settings or the selected provider's defaults and report that inheritance is unavailable.
A present but unverifiable ID follows the selection fallback above and does not authorize creation.

Create the agent in a new local workspace at the member's existing checkout. Replace the resolved
setting placeholders below with validated IDs, omitting flags only for the cases described above:

```bash
paseo run --new-workspace local --cwd '<absolute-member-checkout>' --provider '<selected-provider>' \
  --mode '<resolved-mode-id>' --model '<resolved-model-id>' --thinking '<resolved-thinking-id>' \
  --title 'fs:api:<selected-provider>' --label 'feature-specs.group=<absolute-coordination-root>' \
  --label 'feature-specs.repo=api' --no-wait --json \
  '<authorized task, member navigation, group rules, feature and delivery-record paths, and gates>'
```

Use available provider IDs such as `codex` or `claude`. These inherited values must be passed
explicitly: Paseo 0.17.4's `run` path does not copy the caller's mode/model/thinking configuration.
Do not translate Herdr's native arguments or Claude effort defaults mechanically into Paseo
options.

Explicit `--new-workspace local` matters: a bare `--cwd` can lose to the caller's or inherited
workspace, and `--workspace <id>` uses that workspace's directory. Do not place member agents in
the coordination workspace merely to group their views. This command creates a local workspace
for the existing checkout; it does not request a Git worktree. Within Paseo, the new agent may
also appear as a child of the calling agent; that relationship does not replace the group labels.

Retain the returned `agentId`, then inspect its cwd/provider/state and effective mode/model/thinking.
Check them against the resolved launch choices; investigate any mismatch before further dispatch.
If creation fails or its outcome is uncertain, inspect inventory and workspaces before retrying.
Do not repeat a task just because the command failed to return its expected response.

The initial task follows [project-tab autonomy](specs/cross-repo.md#project-tabs-and-autonomous-progress).
It supplies the outcome, navigation, authorized scope and gates from accepted specs rather than
creating a new task board. Native agents use the daemon's provider environment and permissions;
a shell command in the coordinator and `herdr.json` preparation do not configure that process.
Verify the member's effective instruction entry, group navigation and required write access.
For Claude, follow the [instruction-entry rules](README.md#claude-code); starting in a checkout
does not establish that every relevant group instruction was loaded.

## Continue and retain

For a verified ready member agent, submit a follow-up using the full returned ID. The queue
example requires a caller that is itself a registered Paseo agent on the selected daemon:

```bash
paseo send <full-agent-id> --behavior queue --no-wait --prompt-file '<task-file>' --json
paseo wait <full-agent-id> --timeout 60 --json
paseo inspect <full-agent-id> --json
paseo logs <full-agent-id> --tail 20 --json
```

`--behavior queue` waits for an active turn to end and requires an agent sender. Outside a Paseo
agent, omit that flag and send only after verifying the recipient is ready; human-shell sends
default to interrupting active work. Do not fabricate `PASEO_AGENT_ID` to enable queueing, or send
to a busy agent to bypass its current task. After a timeout, inspect live state, output and
artifacts before resubmitting. Permission requests remain for the user rather than being
auto-approved.

Leave development agents and their workspaces available after success, failure, permission waits
or timeout. Do not automatically stop, archive, delete, reload or detach them. Returned idle or
completed states describe interaction, not feature acceptance. Inspect actual results and
verification; write member progress and combined acceptance to their existing authoritative
delivery records, with navigation links and no extra runtime status file.
