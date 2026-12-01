# Optional Herdr member tabs

This optional group integration selects Herdr automatically for authorized cross-repository
development inside a usable Herdr session. Behavior is tested against Herdr 0.9.5 on Linux.

## Select by environment

Apply the shared [backend-selection policy](specs/cross-repo.md#select-a-collaboration-backend)
before using this guide. For Herdr, check `HERDR_ENV=1` and the installed `herdr` executable,
read the release-matched `herdr --skill`, then use `herdr status` to verify a running, compatible
server. Follow the identity and session checks below before controlling a workspace or member.
Handle failed prerequisites under the shared policy; do not start, restart or upgrade a server
to satisfy automatic selection.

## Open a member

Discover the group's workspace through live workspace/pane information and the coordination cwd;
do not use another client's focus or assume inherited pane IDs are current. Reuse an unambiguous
matching workspace. If none exists, this routing rule authorizes creating one for the requested
development with `herdr workspace create --cwd <coordination-root> --label <group-name> --no-focus`.
Ask for selection if several candidates remain ambiguous. Open only the members needed for the
task, and pass the actual returned workspace ID explicitly to the helper. From the coordination
repository:

```bash
python3 scripts/open_repo_tab.py --workspace <workspace-id> --repo <member-name> --agent codex --dry-run
python3 scripts/open_repo_tab.py --workspace <workspace-id> --repo <member-name> --agent codex
python3 scripts/open_repo_tab.py --workspace <workspace-id> --repo <member-name> --agent claude
python3 scripts/open_repo_tab.py --workspace <workspace-id> --repo <member-name> --agent claude --model opus
python3 scripts/open_repo_tab.py --workspace <workspace-id> --repo <member-name> --agent claude --model opus --effort xhigh
```

When the user specifies a model in conversation (for example, "open the Claude tab with Opus"),
pass that choice through `--model` for this launch. It overrides configured native model arguments
without writing configuration. Omit it when no model was requested: the helper adds no model
argument, leaving configured native arguments or Claude's current default model in effect.
`--dry-run` shows the effective arguments for a new launch; it does not inspect an existing
session. If a matching
live agent exists, the helper rejects an explicit `--model` request with its retained IDs before
submitting a task. Reopen without `--model` to continue the existing conversation; switching a
live model is outside this helper's scope.

For a new Claude agent, optional `--effort low|medium|high|xhigh|max` overrides configured
`--effort` arguments for this launch. Otherwise, configured native effort arguments apply;
when absent, the helper requests `--effort max`. Model omission still uses Claude's current
configured/default model. Pass an effort requested in conversation through this option. It
does not apply to Codex. An explicit `--effort` request on a live agent is rejected before any
prompt, just like `--model`; reopening without either override preserves that conversation.

Claude owns model capability resolution: its [documented behavior](https://code.claude.com/docs/en/model-config#adjust-effort-level)
reduces an unsupported effort to the highest supported level at or below the request. Thus a
model without `max` uses `xhigh` when it supports that level; if it supports neither, the CLI
may choose a lower level. Environment overrides and organization limits also follow Claude's
precedence. The helper does not maintain a model table, probe a paid request or retry a launch.
Dry-run shows requested arguments, not the effective provider-side effort.

Inspect this group's managed member tabs in the selected workspace before opening one. The
helper identifies them by `fs:<member-name>:codex` or `fs:<member-name>:claude`; reuse the existing
managed tab's agent kind and conversation across tasks and features. If none exists, use the
helper to create a managed tab. User-opened sessions and other groups' tabs remain separate even
when their checkout and agent kind match; do not adopt, relabel or prompt them for group work.

Apply the shared one-member-agent rule before invoking the helper: a different agent kind does
not itself justify a second managed tab. Ambiguous layouts, occupied shells or working/blocked
group agents require inspection; do not fall back to a user's separate session.

Project tabs follow [project-tab autonomy](specs/cross-repo.md#project-tabs-and-autonomous-progress).
Accepted requirements and delivery records supply the project's authorized work. An optional
`--prompt` can orient a ready agent to the member navigation, feature outcome, authorization
boundaries, and completion gates, asking it to advance executable tasks across that authorized
scope from the current delivery record. Further prompts follow the coordination boundaries in
the autonomy rules. Verification gates and evidence owners come from the authoritative documents;
include only missing context or explicit overrides in the prompt. Resolve unclear project
responsibilities before implementing the affected change.

For Claude, check the member's effective native/import/symlink entry using the
[Claude adoption rules](README.md#claude-code). The member's local navigation must lead to the
relevant group rules and authoritative record; adding the coordination directory with `--add-dir`
does not automatically load its `AGENTS.md`. Preserve existing symlinks and edit their targets.

The helper waits for a submitted prompt to settle, bounded by `--timeout-ms` (default 60000).
It forwards the supplied prompt without injecting these instructions. A returned idle/done state
is not proof of feature acceptance; inspect the result and actual verification evidence.

## Agent-specific preparation

The helper loads group `herdr.json`, then an optional host profile at
`$XDG_CONFIG_HOME/feature-specs/herdr.json` (default `~/.config/feature-specs/herdr.json`). The host
profile is outside repositories and can serve multiple groups on this machine. The initializer
does not create or copy it to another machine. Group defaults are empty in the bundled assets.

Both files use `agents.codex` and `agents.claude`, with `before_start` shell-command arrays and
native CLI `args` arrays. Host fields override the selected agent's group fields independently:
omission inherits, arrays replace rather than append, and `[]` explicitly clears. Without a host
profile the group values apply; an omitted field defaults to `[]`. Invalid configuration stops
before Herdr control. Dry-run output lists the loaded `config_files` and effective launch settings.

Keep only shared defaults in group configuration. Machine-specific proxy setup, shell functions
and CLI workarounds belong in the host profile after local validation. Either agent may require
different preparation on another machine; no fixed Codex/Claude proxy rule is imposed here.
Preparation runs in the target interactive shell and completes before agent startup. Reusing an
existing conversation does not rerun preparation. A subprocess in another terminal cannot configure
that shell; do not send preparation commands into a running agent or apply one agent kind's
preparation to another.

## Preserve continuation

Follow the shared [session-continuation rules](specs/cross-repo.md#project-tabs-and-autonomous-progress).
The helper returns live pane/agent IDs for inspection and later interaction. Working or blocked
agents do not receive new prompts from this helper. Reopen without `--prompt` to locate an
existing conversation.
