# Optional Paseo adoption

Read this when adding or selecting Paseo for cross-repository member work, or when a present
`PASEO_AGENT_ID` suggests the current interaction is inside Paseo. Existing groups use
their local `PASEO.md` and member navigation. The [cross-repository workflow](cross-repo.md)
continues to own collaboration decisions, feature ownership and evidence.

## Install and select

Add `--paseo` to the cross-repository initializer:

```bash
python3 scripts/init_feature_specs.py <workspace> --cross-repo --paseo --repo api=<checkout>
```

This installs `PASEO.md` with native-agent operations. `--herdr --paseo` can install both options;
neither flag runs a backend. For an adapted group, copy the missing optional guide and merge
its routing into existing entry points instead of overwriting local guidance with initialization.
Localize the guide to the group's established language.

Apply the collaboration decision and user limits before dispatch. Backend precedence is an
explicit task choice, an adopted group default, verified Paseo session context, then Herdr's
environment rule. Without an explicit choice, a present `PASEO_AGENT_ID` calls for read-only
verification under [Select Paseo](../assets/optional/paseo/PASEO.md#select-paseo): inspect that
full ID on the selected local daemon, check its launch context and confirm native operations
are usable. A verified Paseo context automatically selects Paseo for qualifying collaboration,
without asking the user to name the backend again. Environment recognition itself neither
requires nor initiates collaboration.

During authorized group setup, include `--paseo` when explicitly or automatically selected.
For an existing group, use its installed guide; missing optional files belong to authorized
setup/repair, not automatic reinitialization during routine work. The initializer still requires
explicit flags and never probes the runtime.

Inherited markers are candidate context, not a member target or proof of a unique current
process identity. A present but unverifiable Paseo context, or an unavailable selected runtime,
requires reporting the ordinary-workflow fallback; do not silently dispatch through Herdr or
another backend, or start a daemon. With no candidate Paseo context and no explicit choice,
Herdr's environment rule remains available. Installing both guides does not authorize running
both backends for the same member task.

## Operate through native agents

Follow the installed [PASEO.md asset](../assets/optional/paseo/PASEO.md) for group/member labels,
discovery, local-workspace placement, provider choice, follow-up and retention. It uses Paseo's
native `run`, `send`, `inspect`, `wait` and `logs` commands without another control helper.
`repositories.json` remains the only member path map. One managed agent advances each participating
project; existing conversations, personal sessions and other groups stay separate.

For a new member, follow the installed guide's [launch-setting resolution](../assets/optional/paseo/PASEO.md#create-an-absent-member-agent):
explicit task/group settings take precedence; otherwise inherit the verified coordinator's current
mode, effective model and thinking and pass the resolved values through native CLI flags. Existing
conversations retain their settings. The guide handles automatic/unset values and incompatible
provider/model choices without inventing IDs or silently replacing inherited values.

Use the selected local daemon's provider configuration and verify instruction loading and write
permissions. Herdr's shell commands, native CLI flags and Claude effort defaults are not a Paseo
profile. Do not copy machine credentials or silently relax provider permissions during adoption.
Remote daemon paths require separate mapping and are outside this integration.

## Evidence boundary

The command contract was checked using CLI 0.17.4 help and installed source on Linux, plus its
[matching upstream creation source](https://github.com/getpaseo/paseo/blob/v0.17.4/packages/cli/src/commands/agent/run.ts)
and the [official CLI reference](https://paseo.sh/docs/cli). In particular,
`--new-workspace local --cwd <member>` bypasses inherited placement; a bare `--cwd` does not.
The installed `dist/utils/caller-agent.js` resolves `PASEO_AGENT_ID` by fetching and checking
the agent on the selected daemon. Its server injects agent ID, launch cwd and workspace context;
`inspect --json` exposes the ID, cwd and archived state needed for the documented check.
A real local Claude session using the adopted Memory guidance verified its registered context
and selected Paseo with a competing Herdr marker. The [delivery record](../specs/20261130-paseo-selection/plan.md)
links the owning live evidence and its limits. This covers read-only context checks and routing
decisions, not member dispatch, write permissions, queueing or other providers. Initialization
tests cover safe optional installation and coexistence. Check installed capabilities and record
actual versions/results during live adoption.

The installed 0.17.4 `run`, `inspect` and `provider models` source also establishes the explicit
launch-setting contract: `run` forwards supplied mode/model/thinking values, while its server
creation path resolves provider configuration without a parent. `inspect` exposes current mode,
effective model and thinking, with display fallbacks; model catalogs expose thinking IDs per model.
These are static source checks, not live validation of inherited member settings.

Firstmate's older local records supplied useful evidence about inherited markers, terminal IDs
and retained-state risks. Their 0.8/0.9 terminal path and macOS deployment limits do not establish
the current native-agent contract. No Firstmate lifecycle or cleanup policy is adopted here.
