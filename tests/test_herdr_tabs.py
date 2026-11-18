"""Verify the optional Herdr protocol through a stateful substitute executable."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
FAKE_HERDR = r'''
import json,os,re,sys
from pathlib import Path
state_path=Path(os.environ['FS_TEST_STATE'])
log_path=Path(os.environ['FS_TEST_LOG'])
s=json.loads(state_path.read_text())
a=sys.argv[1:]
with log_path.open('a') as stream:
    stream.write(json.dumps(a)+'\n')
def option(key):
    return a[a.index(key)+1]
def finish(value):
    state_path.write_text(json.dumps(s))
    print(json.dumps({'result':value}))
    sys.exit(0)
def fail(message):
    state_path.write_text(json.dumps(s))
    print(json.dumps({'error':{'code':'test_failure','message':message}}),file=sys.stderr)
    sys.exit(1)
method=tuple(a[:2])
if method==('tab','list'):
    finish({'tabs':[tab for tab in s['tabs'] if tab['tab_id'].startswith(option('--workspace')+':')]})
if method==('tab','create'):
    n=len(s['tabs'])+1
    tab={'tab_id':'w-test:t'+str(n),'label':option('--label')}
    pane={'pane_id':'w-test:p'+str(n),'tab_id':tab['tab_id'],'cwd':option('--cwd')}
    s['tabs'].append(tab)
    s['panes'].append(pane)
    finish({'tab':tab,'root_pane':pane})
if method==('pane','list'):
    finish({'panes':[pane for pane in s['panes'] if pane['pane_id'].startswith(option('--workspace')+':')]})
if method==('agent','list'):
    finish({'agents':s['agents']})
if method==('pane','process-info'):
    pane=next(p for p in s['panes'] if p['pane_id']==option('--pane'))
    finish({'process_info':{'shell_pid':100,'foreground_process_group_id':200 if s.get('busy') else 100,
                          'foreground_processes':[{'pid':100,'cwd':pane['cwd']}]}})
if method==('pane','run'):
    s['marker']=re.search(r'FS_BOOTSTRAP_[a-f0-9]+',a[3]).group()
    finish({'type':'ok'})
if method==('pane','wait-output'):
    finish({'matched_line':s['marker']+(':1' if s.get('setup_failed') else ':0')})
if method==('agent','start'):
    pane=next(p for p in s['panes'] if p['pane_id']==option('--pane'))
    agent={'agent':option('--kind'),'name':a[2],'pane_id':pane['pane_id'],'cwd':pane['cwd'],
           'agent_status':'idle','interactive_ready':True}
    s['agents'].append(agent)
    if s.get('startup_blocked'):
        agent.update(agent_status='blocked',interactive_ready=False)
        fail('approval required; agent_not_ready')
    finish({'agent':agent})
if method==('agent','prompt'):
    if s.get('prompt_timeout'):
        fail('timed out waiting for agent status; task may have run')
    agent=next(item for item in s['agents'] if item['pane_id']==a[2])
    agent['agent_status']='done'
    finish({'agent':agent})
fail('unexpected command: '+repr(a))
'''


class HerdrTabTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="feature-specs-herdr-test-")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.member = self.root / "member checkout"
        self.member.mkdir()
        (self.member / ".git").mkdir()
        self.workspace = self.root / "coordination"
        created = subprocess.run(
            [sys.executable, str(ROOT / "scripts/init_feature_specs.py"), str(self.workspace),
             "--cross-repo", "--herdr", "--repo", f"api={self.member}"],
            text=True, capture_output=True,
        )
        self.assertEqual(created.returncode, 0, created.stderr)
        self.config = {
            "agents": {
                "codex": {"before_start": ["proxy"], "args": ["--no-daemon"]},
                "claude": {"before_start": [], "args": []},
            }
        }
        self.host_config_directory = self.root / "host config"
        self.host_config_path = self.host_config_directory / "feature-specs/herdr.json"
        self.host_config_path.parent.mkdir(parents=True)
        self.host_config_path.write_text(json.dumps(self.config))
        self.state_path = self.root / "runtime.json"
        self.log_path = self.root / "calls.jsonl"
        self.state_path.write_text(json.dumps({"tabs": [], "panes": [], "agents": []}))
        bin_directory = self.root / "bin"
        bin_directory.mkdir()
        executable = bin_directory / "herdr"
        executable.write_text(f"#!{sys.executable}\n" + FAKE_HERDR)
        executable.chmod(0o755)
        self.environment = dict(os.environ, HERDR_ENV="1", FS_TEST_STATE=str(self.state_path),
                                FS_TEST_LOG=str(self.log_path),
                                XDG_CONFIG_HOME=str(self.host_config_directory),
                                PATH=str(bin_directory) + os.pathsep + os.environ["PATH"])

    def open_tab(self, *arguments, environment=None):
        return subprocess.run(
            [sys.executable, str(self.workspace / "scripts/open_repo_tab.py"),
             "--workspace", "w-test", "--repo", "api", *arguments],
            env=self.environment if environment is None else environment,
            capture_output=True, text=True,
        )

    def calls(self):
        return [json.loads(line) for line in self.log_path.read_text().splitlines()] if self.log_path.exists() else []

    def update_state(self, **changes):
        state = json.loads(self.state_path.read_text())
        state.update(changes)
        self.state_path.write_text(json.dumps(state))

    def assert_retained(self):
        self.assertTrue(json.loads(self.state_path.read_text())["tabs"])
        for call in self.calls():
            self.assertNotIn("close", call[:2])
            self.assertNotIn("send-keys", call[:2])
            self.assertNotIn("/quit", call)

    def test_herdr_requires_cross_repo_mode(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts/init_feature_specs.py"), str(self.root / "other"), "--herdr"],
            capture_output=True, text=True,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.root / "other").exists())

    def test_optional_installation_is_standalone_and_defaults_have_no_proxy(self):
        self.assertTrue((self.workspace / "HERDR.md").is_file())
        default = json.loads((ROOT / "assets/optional/herdr/herdr.json").read_text())
        self.assertEqual(default["agents"]["codex"]["before_start"], [])
        self.assertEqual(default["agents"]["claude"]["before_start"], [])

    def test_dry_run_has_no_herdr_calls_even_outside_herdr(self):
        environment = dict(self.environment)
        environment.pop("HERDR_ENV")
        result = self.open_tab("--dry-run", environment=environment)
        self.assertEqual(result.returncode, 0, result.stderr)
        preview = json.loads(result.stdout)
        self.assertEqual(preview["before_start"], ["proxy"])
        self.assertEqual(preview["cwd"], str(self.member))
        self.assertEqual(self.calls(), [])

    def test_control_outside_herdr_is_rejected_without_calls(self):
        environment = dict(self.environment)
        environment.pop("HERDR_ENV")
        result = self.open_tab(environment=environment)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.calls(), [])

    def test_codex_preparation_completes_before_start_and_task(self):
        prompt = "检查本仓进度；保留 $HOME 和 $(literal) 原文"
        result = self.open_tab("--prompt", prompt)
        self.assertEqual(result.returncode, 0, result.stderr)
        outcome = json.loads(result.stdout)
        self.assertTrue(outcome["kept_open"])
        self.assertEqual(outcome["agent_status"], "done")
        calls = self.calls()
        methods = [call[:2] for call in calls]
        self.assertLess(methods.index(["pane", "run"]), methods.index(["pane", "wait-output"]))
        self.assertLess(methods.index(["pane", "wait-output"]), methods.index(["agent", "start"]))
        self.assertLess(methods.index(["agent", "start"]), methods.index(["agent", "prompt"]))
        setup = next(call for call in calls if call[:2] == ["pane", "run"])
        self.assertIn("proxy", setup[3])
        start = next(call for call in calls if call[:2] == ["agent", "start"])
        native = start[start.index("--") + 1:]
        self.assertEqual(native, ["--cd", str(self.member), "--add-dir", str(self.workspace), "--no-daemon"])
        submitted = next(call for call in calls if call[:2] == ["agent", "prompt"])
        self.assertEqual(submitted[2:4], [outcome["pane_id"], prompt])
        self.assert_retained()

    def test_claude_does_not_run_codex_preparation_with_this_host_profile(self):
        result = self.open_tab("--agent", "claude")
        self.assertEqual(result.returncode, 0, result.stderr)
        calls = self.calls()
        self.assertFalse(any(call[:2] == ["pane", "run"] for call in calls))
        start = next(call for call in calls if call[:2] == ["agent", "start"])
        self.assertEqual(start[start.index("--") + 1:], ["--add-dir", str(self.workspace), "--effort", "max"])
        self.assert_retained()

    def test_claude_launch_uses_requested_model_without_changing_configuration(self):
        paths = [self.workspace / "herdr.json", self.host_config_path]
        original = [path.read_bytes() for path in paths]
        result = self.open_tab("--agent", "claude", "--model", "opus", "--prompt", "first task")
        self.assertEqual(result.returncode, 0, result.stderr)
        calls = self.calls()
        start = next(call for call in calls if call[:2] == ["agent", "start"])
        self.assertEqual(start[start.index("--") + 1:],
                         ["--add-dir", str(self.workspace), "--model", "opus", "--effort", "max"])
        self.assertTrue(json.loads(result.stdout)["prompt_submitted"])
        self.assertEqual([path.read_bytes() for path in paths], original)
        self.assert_retained()

    def test_requested_model_overrides_configured_model_in_dry_run(self):
        for kind, configured in [("claude", ["--model", "sonnet"]),
                                 ("claude", ["--model=sonnet"]),
                                 ("codex", ["-m", "configured-model"]),
                                 ("codex", ["-mconfigured-model"])]:
            with self.subTest(agent=kind, configured=configured):
                other_args = ["--add-dir", str(self.root)]
                profile = {"agents": {kind: {"args": [*other_args, *configured]}}}
                self.host_config_path.write_text(json.dumps(profile))
                result = self.open_tab("--agent", kind, "--model", "requested-model", "--dry-run")
                self.assertEqual(result.returncode, 0, result.stderr)
                prefix = ["--add-dir", str(self.workspace)]
                if kind == "codex":
                    prefix = ["--cd", str(self.member), *prefix]
                expected = prefix + other_args + ["--model", "requested-model"]
                if kind == "claude":
                    expected.extend(["--effort", "max"])
                self.assertEqual(json.loads(result.stdout)["native_args"], expected)
        self.assertEqual(self.calls(), [])

    def test_omitted_model_preserves_configuration_and_has_no_previous_override(self):
        profile = {"agents": {"claude": {"args": ["--model", "sonnet"]}}}
        self.host_config_path.write_text(json.dumps(profile))
        first = self.open_tab("--agent", "claude", "--model", "opus", "--dry-run")
        self.assertEqual(first.returncode, 0, first.stderr)
        second = self.open_tab("--agent", "claude", "--dry-run")
        self.assertEqual(second.returncode, 0, second.stderr)
        self.assertEqual(json.loads(second.stdout)["native_args"],
                         ["--add-dir", str(self.workspace), "--model", "sonnet", "--effort", "max"])
        self.assertEqual(self.calls(), [])

    def test_empty_model_is_rejected_before_herdr_control(self):
        for model in ["", "   "]:
            with self.subTest(model=model):
                result = self.open_tab("--agent", "claude", "--model", model)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("--model must be non-empty", result.stderr)
        self.assertEqual(self.calls(), [])

    def test_claude_effort_defaults_to_max_without_selecting_a_model(self):
        result = self.open_tab("--agent", "claude", "--dry-run")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["native_args"],
                         ["--add-dir", str(self.workspace), "--effort", "max"])
        self.assertEqual(self.calls(), [])

    def test_explicit_claude_effort_overrides_configuration_without_persisting(self):
        for configured in [["--effort", "low"], ["--effort=low"]]:
            with self.subTest(configured=configured):
                profile = {"agents": {"claude": {"args": ["--verbose", *configured]}}}
                self.host_config_path.write_text(json.dumps(profile))
                paths = [self.workspace / "herdr.json", self.host_config_path]
                original = [path.read_bytes() for path in paths]
                for effort in ["low", "medium", "high", "xhigh", "max"]:
                    with self.subTest(effort=effort):
                        result = self.open_tab("--agent", "claude", "--effort", effort, "--dry-run")
                        self.assertEqual(result.returncode, 0, result.stderr)
                        self.assertEqual(json.loads(result.stdout)["native_args"],
                                         ["--add-dir", str(self.workspace), "--verbose", "--effort", effort])
                self.assertEqual([path.read_bytes() for path in paths], original)
                inherited = self.open_tab("--agent", "claude", "--dry-run")
                self.assertEqual(inherited.returncode, 0, inherited.stderr)
                self.assertEqual(json.loads(inherited.stdout)["native_args"],
                                 ["--add-dir", str(self.workspace), "--verbose", *configured])
        self.assertEqual(self.calls(), [])

    def test_explicit_model_and_effort_reach_new_claude_agent(self):
        result = self.open_tab("--agent", "claude", "--model", "sonnet", "--effort", "xhigh")
        self.assertEqual(result.returncode, 0, result.stderr)
        start = next(call for call in self.calls() if call[:2] == ["agent", "start"])
        self.assertEqual(start[start.index("--") + 1:],
                         ["--add-dir", str(self.workspace), "--model", "sonnet", "--effort", "xhigh"])
        self.assert_retained()

    def test_claude_effort_cannot_be_requested_for_codex(self):
        result = self.open_tab("--agent", "codex", "--effort", "max", "--dry-run")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("--effort requires --agent claude", result.stderr)
        self.assertEqual(self.calls(), [])

    def test_invalid_effort_is_rejected_without_herdr_control(self):
        result = self.open_tab("--agent", "claude", "--effort", "invalid", "--dry-run")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.calls(), [])

    def test_explicit_effort_on_live_claude_agent_does_not_submit_a_task(self):
        first = self.open_tab("--agent", "claude")
        self.assertEqual(first.returncode, 0, first.stderr)
        previous_calls = len(self.calls())
        before = json.loads(first.stdout)
        result = self.open_tab("--agent", "claude", "--effort", "high", "--prompt", "do not submit")
        self.assertNotEqual(result.returncode, 0)
        after = json.loads(result.stderr)
        self.assertIn("--effort only applies when starting a new agent", after["error"])
        self.assertEqual(after["agent_name"], before["agent_name"])
        self.assertEqual(after["pane_id"], before["pane_id"])
        self.assertFalse(any(call[:2] in [["tab", "create"], ["pane", "run"],
                                         ["agent", "start"], ["agent", "prompt"]]
                             for call in self.calls()[previous_calls:]))
        reopened = self.open_tab("--agent", "claude", "--prompt", "continue the session")
        self.assertEqual(reopened.returncode, 0, reopened.stderr)
        self.assertEqual(json.loads(reopened.stdout)["agent_name"], before["agent_name"])
        self.assertTrue(json.loads(reopened.stdout)["prompt_submitted"])
        self.assert_retained()

    def test_requested_model_on_live_agent_keeps_conversation_without_submitting_task(self):
        first = self.open_tab("--agent", "claude")
        self.assertEqual(first.returncode, 0, first.stderr)
        before = json.loads(first.stdout)
        state_before = self.state_path.read_bytes()
        previous_calls = len(self.calls())
        result = self.open_tab("--agent", "claude", "--model", "opus", "--prompt", "do not submit")
        self.assertNotEqual(result.returncode, 0)
        after = json.loads(result.stderr)
        self.assertIn("--model only applies when starting a new agent", after["error"])
        self.assertEqual(after["pane_id"], before["pane_id"])
        self.assertEqual(after["agent_name"], before["agent_name"])
        self.assertEqual(self.state_path.read_bytes(), state_before)
        self.assertFalse(any(call[:2] in [["tab", "create"], ["pane", "run"],
                                         ["agent", "start"], ["agent", "prompt"]]
                             for call in self.calls()[previous_calls:]))
        self.assert_retained()

    def test_missing_host_profile_uses_group_arguments_without_preparation(self):
        self.host_config_path.unlink()
        group = {"agents": {"codex": {"args": ["--sandbox", "workspace-write"]}}}
        (self.workspace / "herdr.json").write_text(json.dumps(group))
        result = self.open_tab()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["config_files"], [str(self.workspace / "herdr.json")])
        calls = self.calls()
        self.assertFalse(any(call[:2] == ["pane", "run"] for call in calls))
        start = next(call for call in calls if call[:2] == ["agent", "start"])
        self.assertEqual(start[start.index("--") + 1:],
                         ["--cd", str(self.member), "--add-dir", str(self.workspace),
                          "--sandbox", "workspace-write"])

    def test_host_fields_override_individually_and_arrays_replace(self):
        group = {"agents": {"codex": {"before_start": ["shared_setup"],
                                       "args": ["--sandbox", "workspace-write"]}}}
        group_path = self.workspace / "herdr.json"
        group_path.write_text(json.dumps(group))
        original = group_path.read_bytes()
        self.host_config_path.write_text(json.dumps({"agents": {"codex": {"before_start": ["machine_setup"]}}}))
        result = self.open_tab("--dry-run")
        self.assertEqual(result.returncode, 0, result.stderr)
        preview = json.loads(result.stdout)
        self.assertEqual(preview["before_start"], ["machine_setup"])
        self.assertEqual(preview["native_args"][-2:], ["--sandbox", "workspace-write"])
        self.assertEqual(preview["config_files"], [str(group_path), str(self.host_config_path)])
        self.assertEqual(group_path.read_bytes(), original)

    def test_empty_host_lists_clear_group_preparation_and_arguments(self):
        group = {"agents": {"codex": {"before_start": ["shared_setup"], "args": ["--no-daemon"]}}}
        (self.workspace / "herdr.json").write_text(json.dumps(group))
        self.host_config_path.write_text(json.dumps({"agents": {"codex": {"before_start": [], "args": []}}}))
        result = self.open_tab()
        self.assertEqual(result.returncode, 0, result.stderr)
        calls = self.calls()
        self.assertFalse(any(call[:2] == ["pane", "run"] for call in calls))
        start = next(call for call in calls if call[:2] == ["agent", "start"])
        self.assertEqual(start[start.index("--") + 1:],
                         ["--cd", str(self.member), "--add-dir", str(self.workspace)])

    def test_another_host_can_prepare_claude_without_preparing_codex(self):
        profile = {"agents": {"codex": {"before_start": [], "args": []},
                               "claude": {"before_start": ["machine_claude_setup"], "args": ["--verbose"]}}}
        self.host_config_path.write_text(json.dumps(profile))
        codex = self.open_tab()
        claude = self.open_tab("--agent", "claude")
        self.assertEqual(codex.returncode, 0, codex.stderr)
        self.assertEqual(claude.returncode, 0, claude.stderr)
        calls = self.calls()
        setups = [call for call in calls if call[:2] == ["pane", "run"]]
        self.assertEqual(len(setups), 1)
        self.assertEqual(setups[0][2], json.loads(claude.stdout)["pane_id"])
        self.assertIn("machine_claude_setup", setups[0][3])
        start = next(call for call in calls if call[:2] == ["agent", "start"]
                     and call[call.index("--kind") + 1] == "claude")
        self.assertEqual(start[start.index("--") + 1:],
                         ["--add-dir", str(self.workspace), "--verbose", "--effort", "max"])
        self.assert_retained()

    def test_partial_host_agent_map_preserves_other_agent_group_settings(self):
        group = {"agents": {"claude": {"before_start": ["shared_claude_setup"], "args": ["--verbose"]}}}
        (self.workspace / "herdr.json").write_text(json.dumps(group))
        self.host_config_path.write_text(json.dumps({"agents": {"codex": self.config["agents"]["codex"]}}))
        result = self.open_tab("--agent", "claude")
        self.assertEqual(result.returncode, 0, result.stderr)
        setup = next(call for call in self.calls() if call[:2] == ["pane", "run"])
        self.assertIn("shared_claude_setup", setup[3])
        start = next(call for call in self.calls() if call[:2] == ["agent", "start"])
        self.assertEqual(start[start.index("--") + 1:],
                         ["--add-dir", str(self.workspace), "--verbose", "--effort", "max"])

    def test_invalid_host_settings_fail_before_herdr_calls(self):
        for profile in ["{invalid", json.dumps({"agents": []}),
                        json.dumps({"agents": {"codex": {"before_start": "proxy"}}})]:
            with self.subTest(profile=profile):
                self.host_config_path.write_text(profile)
                result = self.open_tab()
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(self.calls(), [])

    def test_host_changes_preserve_the_live_agent_without_new_preparation(self):
        first = self.open_tab()
        self.assertEqual(first.returncode, 0, first.stderr)
        before = json.loads(first.stdout)
        previous_calls = len(self.calls())
        profile = {"agents": {"codex": {"before_start": ["different_host_setup"], "args": []}}}
        self.host_config_path.write_text(json.dumps(profile))
        second = self.open_tab()
        self.assertEqual(second.returncode, 0, second.stderr)
        after = json.loads(second.stdout)
        self.assertEqual(after["agent_name"], before["agent_name"])
        self.assertEqual(after["pane_id"], before["pane_id"])
        self.assertFalse(any(call[:2] in [["pane", "run"], ["agent", "start"]]
                             for call in self.calls()[previous_calls:]))
        self.assert_retained()

    def test_reopen_reuses_conversation_without_bootstrap_or_duplicate_tab(self):
        first = self.open_tab("--prompt", "first task")
        self.assertEqual(first.returncode, 0, first.stderr)
        before = json.loads(first.stdout)
        second = self.open_tab("--prompt", "second task")
        self.assertEqual(second.returncode, 0, second.stderr)
        after = json.loads(second.stdout)
        self.assertEqual(after["pane_id"], before["pane_id"])
        self.assertEqual(after["agent_name"], before["agent_name"])
        self.assertTrue(after["reused_tab"] and after["reused_agent"])
        methods = [call[:2] for call in self.calls()]
        for method in [["tab", "create"], ["pane", "run"], ["agent", "start"]]:
            self.assertEqual(methods.count(method), 1)
        self.assertEqual(methods.count(["agent", "prompt"]), 2)
        self.assert_retained()

    def test_personal_agent_is_preserved_while_group_agent_is_created_and_reused(self):
        for kind in ["codex", "claude"]:
            with self.subTest(agent=kind):
                personal = {"agent": kind, "name": "personal-" + kind, "pane_id": "w-test:p1",
                            "cwd": str(self.member), "agent_status": "idle", "interactive_ready": True}
                self.update_state(
                    tabs=[{"tab_id": "w-test:t1", "label": "api"}],
                    panes=[{"pane_id": "w-test:p1", "tab_id": "w-test:t1", "cwd": str(self.member)}],
                    agents=[personal],
                )
                previous_calls = len(self.calls())
                first = self.open_tab("--agent", kind, "--prompt", "first group task")
                self.assertEqual(first.returncode, 0, first.stderr)
                created = json.loads(first.stdout)
                self.assertFalse(created["reused_tab"] or created["reused_agent"])
                self.assertNotEqual(created["pane_id"], personal["pane_id"])

                second = self.open_tab("--agent", kind, "--prompt", "next group task")
                self.assertEqual(second.returncode, 0, second.stderr)
                reused = json.loads(second.stdout)
                self.assertTrue(reused["reused_tab"] and reused["reused_agent"])
                self.assertEqual(reused["pane_id"], created["pane_id"])
                self.assertEqual(reused["agent_name"], created["agent_name"])
                state = json.loads(self.state_path.read_text())
                self.assertEqual(state["agents"][0], personal)
                self.assertEqual(state["tabs"], [{"tab_id": "w-test:t1", "label": "api"},
                                                {"tab_id": created["tab_id"], "label": f"fs:api:{kind}"}])
                calls = self.calls()[previous_calls:]
                self.assertEqual(sum(call[:2] == ["tab", "create"] for call in calls), 1)
                self.assertEqual(sum(call[:2] == ["agent", "start"] for call in calls), 1)
                prompts = [call for call in calls if call[:2] == ["agent", "prompt"]]
                self.assertEqual([call[2] for call in prompts], [created["pane_id"]] * 2)
                self.assert_retained()

    def test_other_workspace_managed_agent_is_not_reused(self):
        other = {"agent": "codex", "name": "other-group", "pane_id": "w-other:p1",
                 "cwd": str(self.member), "agent_status": "idle", "interactive_ready": True}
        self.update_state(
            tabs=[{"tab_id": "w-other:t1", "label": "fs:api:codex"}],
            panes=[{"pane_id": "w-other:p1", "tab_id": "w-other:t1", "cwd": str(self.member)}],
            agents=[other],
        )
        result = self.open_tab("--prompt", "current group task")
        self.assertEqual(result.returncode, 0, result.stderr)
        created = json.loads(result.stdout)
        self.assertFalse(created["reused_tab"] or created["reused_agent"])
        self.assertNotEqual(created["pane_id"], other["pane_id"])
        state = json.loads(self.state_path.read_text())
        self.assertEqual(state["agents"][0], other)
        submitted = next(call for call in self.calls() if call[:2] == ["agent", "prompt"])
        self.assertEqual(submitted[2], created["pane_id"])
        self.assert_retained()

    def test_failed_preparation_keeps_tab_and_does_not_start_agent(self):
        self.update_state(setup_failed=True)
        result = self.open_tab()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("pane_id", json.loads(result.stderr))
        self.assertFalse(any(call[:2] == ["agent", "start"] for call in self.calls()))
        self.assert_retained()

    def test_busy_shell_keeps_tab_without_sending_commands(self):
        self.update_state(busy=True)
        result = self.open_tab()
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(any(call[:2] in [["pane", "run"], ["agent", "start"]] for call in self.calls()))
        self.assert_retained()

    def test_startup_approval_keeps_tab_without_answering(self):
        self.update_state(startup_blocked=True)
        result = self.open_tab()
        self.assertNotEqual(result.returncode, 0)
        retained = json.loads(result.stderr)
        before = len(self.calls())
        reopened = self.open_tab()
        self.assertEqual(reopened.returncode, 0, reopened.stderr)
        agent = json.loads(reopened.stdout)
        self.assertEqual(agent["pane_id"], retained["pane_id"])
        self.assertTrue(agent["reused_agent"])
        self.assertEqual(agent["agent_status"], "blocked")
        self.assertFalse(any(call[:2] in [["pane", "run"], ["agent", "start"], ["agent", "prompt"]]
                             for call in self.calls()[before:]))
        self.assert_retained()

    def test_working_or_blocked_agent_does_not_receive_new_task(self):
        self.assertEqual(self.open_tab().returncode, 0)
        state = json.loads(self.state_path.read_text())
        state["tabs"].append({"tab_id": "w-test:t2", "label": "personal"})
        state["panes"].append({"pane_id": "w-test:p2", "tab_id": "w-test:t2", "cwd": str(self.member)})
        personal = {"agent": "codex", "name": "personal", "pane_id": "w-test:p2",
                    "cwd": str(self.member), "agent_status": "idle", "interactive_ready": True}
        state["agents"].append(personal)
        self.state_path.write_text(json.dumps(state))
        previous_calls = len(self.calls())
        for status in ["working", "blocked", "unknown"]:
            with self.subTest(status=status):
                state = json.loads(self.state_path.read_text())
                state["agents"][0]["agent_status"] = status
                self.state_path.write_text(json.dumps(state))
                result = self.open_tab("--prompt", "do not inject this")
                self.assertNotEqual(result.returncode, 0)
        self.assertFalse(any(call[:2] in [["tab", "create"], ["pane", "run"],
                                         ["agent", "start"], ["agent", "prompt"]]
                             for call in self.calls()[previous_calls:]))
        self.assertEqual(json.loads(self.state_path.read_text())["agents"][1], personal)
        self.assert_retained()

    def test_prompt_timeout_keeps_conversation_and_does_not_retry(self):
        self.update_state(prompt_timeout=True)
        result = self.open_tab("--prompt", "may already have run")
        self.assertNotEqual(result.returncode, 0)
        self.assertTrue(json.loads(self.state_path.read_text())["agents"])
        self.assertEqual(sum(call[:2] == ["agent", "prompt"] for call in self.calls()), 1)
        self.assert_retained()


if __name__ == "__main__":
    unittest.main()
