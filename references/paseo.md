# Optional Paseo adoption

Read this when adopting Paseo for cross-repository member work. Existing groups use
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
Follow the [existing-group adoption rules](cross-repo.md#initialize-the-coordination-files) to
merge required shared policy sections before updating the guide. Localize it to the group's language.

Apply the shared [backend-selection policy](../assets/optional/cross-repo/specs/cross-repo.md#select-a-collaboration-backend)
for automatic context selection, setup scope, and failure handling.

## Operate through native agents

Follow the group's installed `PASEO.md`; the bundled [guide](../assets/optional/paseo/PASEO.md)
supplies the setup template. It owns runtime readiness, context/identity verification, member
discovery, local-workspace placement, launch-setting inheritance, and continuation. Adoption must
verify the member's effective instruction entry and write permissions, not merely install the file.
The backend uses native agent commands without another control helper.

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
